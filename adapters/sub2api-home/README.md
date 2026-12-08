# Sub2API / SPA Zero-JS Strict-CSP Home Theme

A drop-in, zero-JavaScript landing page fragment engineered for self-hosted AI consoles (such as Sub2API, New API, or any SPA with strict `script-src` CSP headers).

## Why Scoped Zero-JS?
- **Strict CSP compliant**: `0 <script>` tags and `0` inline event handlers (`onclick`, `onload`, etc.).
- **Zero host pollution**: Every CSS rule is strictly scoped under `.ig-scope`, leaving `/login`, `/keys`, and admin routes completely untouched.
- **Tailwind preflight safe**: Uses `:where(.ig-scope) a` + high-specificity anchor button selectors so host frameworks cannot override button text contrast.

## 30-Second Setup
1. Open your admin settings → Custom Home Content (`home_content`).
2. Paste the contents of [`index.fragment.html`](./index.fragment.html).
3. Replace `Aura AI`, brand links, and accent tokens (`--ig-primary`, `--ig-gold`) with your own brand.
4. Save and refresh `/home` (if your host caches SSR HTML, restart the service once).
