import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from validate_skills import check_collection


class CollectionTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.folder = self.root / "skills/example"
        self.folder.mkdir(parents=True)
        self.router = self.root / "AGENTS.md"
        self.router.write_text("`.agents/skills/example/`")
        self.entry = self.folder / "SKILL.md"
        self.text = "---\nname: example\ndescription: >\n  Use for examples.\n---\nInstructions"
        self.entry.write_text(self.text)

    def test_discovery(self):
        self.assertEqual(check_collection(self.root, "│    example\n"), 1)
        with self.assertRaisesRegex(ValueError, "did not discover"):
            check_collection(self.root, "│    example-extra\n")

    def test_metadata(self):
        for invalid in ["name: wrong", "name: example\nname: example", "name: [",
                        "name: Invalid_Name", "name: null"]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.entry.write_text(self.text.replace("name: example", invalid))
                check_collection(self.root)

    def test_reference(self):
        refs = self.folder / "references"
        refs.mkdir()
        (refs / "topic.md").write_text("Content")
        with self.assertRaisesRegex(ValueError, "link topic.md"):
            check_collection(self.root)
        self.entry.write_text(self.text + "\n[Topic](./references/topic.md)")
        self.assertEqual(check_collection(self.root), 1)

    def test_isolation(self):
        for invalid in ["[file](../../AGENTS.md)", "[file](missing.md)",
                        "/home/example/local", "<skill-name>"]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.entry.write_text(self.text + "\n" + invalid)
                check_collection(self.root)

    def test_routing(self):
        self.router.write_text("`.agents/skills/obsolete/`")
        with self.assertRaisesRegex(ValueError, "routes"):
            check_collection(self.root)
