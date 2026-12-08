# Iceglass CSS（冰璃纯 CSS 设计系统）

[English](./README.md) · [在线交互预览](https://yan9651688.github.io/iceglass-css/)

一套极简轻量的**冰白薰衣草 × 午夜钴蓝**纯 CSS 设计系统，专为现代 AI 工作台、双栏图文文档站、视觉灵感画廊以及严格 CSP 的自托管控制台首页打造。

## 核心特点

- **极致轻量零依赖**：单文件压缩后 **< 5 KB gzip**（约 4.7 KB），**0 运行时 JS**，**0 `!important`**，原生中文与现代无衬线字体栈。
- **原生 CSS `@layer` 分层**：按 `ig.tokens` → `ig.base` → `ig.components` → `ig.layout` 清晰隔离，无缝兼容纯 HTML 与 Tailwind 项目。
- **亮暗双模对等 + 4 色一键换肤**：支持 `html.dark` / `data-theme="dark"`，一行 `data-ig-accent="iris|emerald|rose"` 切换全站主题色，全部核心对比度通过 WCAG AA（≥ 4.5:1）自动校验。
- **3 套开箱极简模板**：工作台官网（`landing.html`）、双栏文档站（`docs.html`）、视觉画廊（`gallery.html`），均仅引入 1 个 CSS 文件。
- **Sub2API / SPA 零 JS 严格 CSP 主题包（`adapters/sub2api-home/`）**：0 `<script>`、0 内联事件、100% `.ig-scope` 作用域隔离且防宿主 Tailwind 覆盖，直接粘贴进后台自定义首页字段即可生效。

## 5 秒上手

在 `<head>` 引入单文件样式：

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/yan9651688/iceglass-css@main/dist/iceglass.min.css">
```

切换暗色或主题色：

```html
<html class="dark" data-ig-accent="emerald">
```

## 本地构建与质量校验

```bash
python3 scripts/build.py
python3 scripts/verify.py
```

## 开源协议

[MIT](./LICENSE)
