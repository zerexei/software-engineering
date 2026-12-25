---
name: adrelle-design-system
description: Use for UI work in packages that define or depend on @adrelle/design-system. Check the relevant package.json and reuse the installed tokens, classes and components.
---

## Guidelines

- Check `package.json` first; whenever `@adrelle/design-system` is present, use its tokens, classes, and components instead of creating custom CSS or an ad-hoc design system.
- Inspect the installed package version's exports and CSS entrypoints (`node_modules/@adrelle/design-system/` or local `src/css/`) to confirm exact token names, component classes, and layout utilities—never guess obsolete classes.
- Use CSS variables and semantic theme tokens for colors, borders, radii, and spacing; rely on `.dark` on `:root` (`<html class="dark">`) to switch themes instead of adding manual `dark:` utility prefixes.
- Never introduce AI visual artifacts (purple glow orbs, decorative emojis in buttons/headers, or arbitrary non-standard border radii).

## Patterns

### Stylesheet Setup (Tailwind CSS v4)

```css
@import "tailwindcss";
@import "@adrelle/design-system/app.css";
```

For projects without Tailwind, import the bundle directly:

```css
@import "@adrelle/design-system";
```

## Verification

- Verify all UI components reuse `@adrelle/design-system` classes/tokens matching the installed version.
- Verify dark/light mode toggles cleanly via `.dark` on `<html>` with no broken contrast.
- Run the project's build/lint checks and inspect rendered states if UI changed.
- Report failed or skipped checks.
