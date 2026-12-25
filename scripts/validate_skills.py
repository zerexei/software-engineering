"""Check the flat skill collection and optionally compare CLI discovery."""
import argparse
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)]+)\)")
PLACEHOLDER = re.compile(r"\[TODO\b|<skill-name>|<What the skill|<expected behavior>|<filename>")
LOCAL_PATH = re.compile(r"file:///|/(?:home|Users)/[^/\s]+/|[A-Za-z]:\\Users\\")


def metadata(text):
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match or not match[2].strip():
        raise ValueError("expected YAML frontmatter and instructions")
    header = yaml.safe_load(match[1])
    if not isinstance(header, dict):
        raise ValueError("expected a YAML mapping")
    if len(yaml.compose(match[1], Loader=yaml.SafeLoader).value) != len(header):
        raise ValueError("duplicate frontmatter keys")
    name, description = header.get("name"), header.get("description")
    if not isinstance(name, str) or len(name) > 64 or not re.fullmatch(
        r"[a-z0-9]+(?:-[a-z0-9]+)*", name
    ):
        raise ValueError("invalid skill name")
    if (not isinstance(description, str) or not description.strip()
            or len(description) > 1024 or re.search(r"[<>]", description)):
        raise ValueError("invalid description")
    return name


def validate(folder):
    if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob("*")):
        raise ValueError("unexpected symlink")
    entry = folder / "SKILL.md"
    name = metadata(entry.read_text(encoding="utf8"))
    if name != folder.name:
        raise ValueError(f"name {name!r} must match folder")
    linked = set()
    for doc in folder.rglob("*.md"):
        text = doc.read_text(encoding="utf8")
        if PLACEHOLDER.search(text) or LOCAL_PATH.search(text):
            raise ValueError(f"{doc.name} contains a placeholder or machine-specific path")
        for link in LINK.findall(text):
            if link.startswith(("https://", "http://", "#")):
                continue
            target = Path(link.partition("#")[0])
            file = (doc.parent / target).resolve()
            if target.is_absolute() or not file.is_relative_to(folder) or not file.is_file():
                raise ValueError(f"{doc.name} has broken or external file link {link}")
            if doc == entry:
                linked.add(file)
    for ref in (folder / "references").rglob("*.md"):
        if ref not in linked:
            raise ValueError(f"link {ref.name} from SKILL.md")


def check_collection(root, listing=None):
    folders = [p for p in (root / "skills").iterdir() if p.is_dir()]
    if not folders:
        raise ValueError("empty collection")
    expected = {p.name for p in folders}
    router = (root / "AGENTS.md").read_text(encoding="utf8")
    routes = re.findall(r"`\.agents/skills/([^/]+)/`", router)
    if sorted(routes) != sorted(expected):
        raise ValueError(f"duplicate or inconsistent routes: {sorted(set(routes) ^ expected)}")
    for folder in sorted(folders):
        try:
            validate(folder)
        except (OSError, ValueError, yaml.YAMLError) as error:
            raise ValueError(f"{folder.name}: {error}") from error
    if listing is not None:
        plain = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", listing)
        lines = {line.strip(" │") for line in plain.splitlines()}
        if missing := expected - lines:
            raise ValueError(f"CLI did not discover {sorted(missing)}")
    return len(folders)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli-list", type=Path, help="Output of skills add . --list")
    args = parser.parse_args()
    try:
        listing = args.cli_list.read_text(encoding="utf8") if args.cli_list else None
        count = check_collection(ROOT / ".agents", listing)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Validated {count} skills")
