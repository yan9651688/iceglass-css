# Iceglass CSS

[简体中文](./README.zh-CN.md) · [Live Showcase](https://yan9651688.github.io/iceglass-css/)

A lightweight, **zero-JS pure CSS design system** with an ice-lavender & cobalt editorial aesthetic—built for modern AI workspaces, clean documentation, visual galleries, and strict-CSP self-hosted SPAs.

## Highlights

- **Tiny & Zero-Dependency**: Single minified CSS file under **5 KB gzip** (~4.7 KB), zero runtime JavaScript, zero `!important`.
- **Native CSS `@layer`**: Clean cascade (`ig.tokens` → `ig.base` → `ig.components` → `ig.layout`) that drops cleanly into plain HTML or Tailwind projects.
- **Light & Dark Parity + 4 Accents**: Toggle `html.dark` (or `data-theme="dark"`) and swap accents via `data-ig-accent="iris|emerald|rose"`—all core pairs verified for WCAG AA (`≥ 4.5:1`).
- **3 Ready-to-Ship Templates**: Workspace Landing, Two-Column Docs, and Visual Gallery—each powered by one CSS file.
- **Strict-CSP SPA Home Pack (`adapters/sub2api-home/`)**: Zero `<script>`, zero inline handlers, 100% `.ig-scope` isolated fragment ready to paste into Sub2API, New API, or any locked-down admin console.

## Quick Start

Drop one stylesheet into your `<head>`:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/yan9651688/iceglass-css@main/dist/iceglass.min.css">
```

Toggle dark mode or swap accent colors with a single attribute on `<html>`:

```html
<html class="dark" data-ig-accent="iris">
```

## Repository Structure

```text
iceglass-css/
├── src/                      # Layered source CSS (@layer tokens, base, components, layout)
├── dist/                     # Prebuilt iceglass.css, iceglass.min.css, iceglass.tokens.css
├── templates/                # 3 drop-in pages: landing.html, docs.html, gallery.html
├── adapters/sub2api-home/    # Zero-JS strict-CSP scoped landing fragment (.ig-scope)
├── docs/                     # Interactive GitHub Pages showcase
└── scripts/                  # Zero-dependency build.py & verify.py (WCAG AA + CSP + size gate)
```

## Build & Verify Locally

```bash
python3 scripts/build.py
python3 scripts/verify.py
```

## License

[MIT](./LICENSE)
