#!/usr/bin/env python3
"""Automated quality gate for Iceglass CSS:
1. Zero !important and <= 12 KB gzip budget
2. WCAG AA (>= 4.5:1) contrast checks for Light & Dark core pairs
3. Strict-CSP zero-JS & .ig-scope isolation checks for adapters/sub2api-home/
4. Clean-room privacy scan (zero private domains or proprietary brand leaks)
"""
import gzip
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def rel_luminance(rgb: tuple[float, float, float]) -> float:
    def ch(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(c1: str, c2: str) -> float:
    l1 = rel_luminance(hex_to_rgb(c1))
    l2 = rel_luminance(hex_to_rgb(c2))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_css_budget():
    full_css = (ROOT / 'dist/iceglass.css').read_text(encoding='utf-8')
    min_css = (ROOT / 'dist/iceglass.min.css').read_text(encoding='utf-8')
    assert '!important' not in full_css, 'Core CSS must contain zero !important declarations'
    assert '@layer ig.tokens, ig.base, ig.components, ig.layout;' in full_css
    gz = len(gzip.compress(min_css.encode('utf-8'), compresslevel=9))
    assert gz <= 12 * 1024, f'gzip size {gz} exceeds 12 KB budget'
    print(f'[PASS] CSS purity & budget: 0 !important, gzip={gz} B ({gz/1024:.2f} KB <= 12 KB)')


def check_wcag_contrast():
    pairs = [
        # Light mode
        ('Light ink on bg', '#151633', '#f7f8ff', 4.5),
        ('Light ink-2 on bg', '#4c506b', '#f7f8ff', 4.5),
        ('Light primary button text', '#ffffff', '#3354f4', 4.5),
        ('Light dark button text', '#f7f8ff', '#151633', 4.5),
        ('Light accent pill text', '#4b39c6', '#ece8ff', 4.5),
        ('Light warm pill text', '#734c00', '#fff2cc', 4.5),
        # Dark mode
        ('Dark ink on bg', '#f1f3ff', '#0f1120', 4.5),
        ('Dark ink-2 on bg', '#bcc3df', '#0f1120', 4.5),
        ('Dark primary button text', '#0b0d1f', '#637eff', 4.5),
        ('Dark light button text', '#0f1120', '#f1f3ff', 4.5),
    ]
    for label, fg, bg, minimum in pairs:
        ratio = contrast_ratio(fg, bg)
        assert ratio >= minimum, f'WCAG AA fail for {label}: {ratio:.2f} < {minimum}'
    print(f'[PASS] WCAG AA contrast: {len(pairs)}/{len(pairs)} light & dark pairs >= 4.5:1')


def check_sub2api_fragment():
    frag = (ROOT / 'adapters/sub2api-home/index.fragment.html').read_text(encoding='utf-8')
    low = frag.lower()
    assert '<script' not in low, 'Sub2API fragment must contain 0 <script> tags'
    assert not re.search(r'\bon[a-z]+\s*=', low), 'Sub2API fragment must contain 0 inline event handlers'
    style = re.search(r'<style>(.*?)</style>', frag, re.S).group(1)
    style = re.sub(r'/\*[\s\S]*?\*/', '', style)
    for line in style.splitlines():
        s = line.strip()
        if s.endswith('{') and not s.startswith('@'):
            assert '.ig-scope' in s, f'Unscoped selector in Sub2API fragment: {s}'
    print('[PASS] Strict-CSP Sub2API fragment: 0 <script>, 0 on*=, 100% .ig-scope isolated')


def check_clean_room():
    forbidden = ('ydata', 'yituo', '144.34.146.54', 'svip', 'gateway-ebce5d9372', 'sk-')
    scanned = 0
    for p in ROOT.rglob('*'):
        if not p.is_file() or '.git' in p.parts:
            continue
        if p.name == 'verify.py':
            continue
        if p.suffix in {'.css', '.html', '.md', '.json', '.py', '.txt'} or p.name == 'LICENSE':
            txt = p.read_text(encoding='utf-8', errors='ignore').lower()
            scanned += 1
            for bad in forbidden:
                assert bad not in txt, f'Clean-room violation "{bad}" in {p.relative_to(ROOT)}'
    print(f'[PASS] Clean-room scan: {scanned} files checked, 0 private terms or leaks')


if __name__ == '__main__':
    check_css_budget()
    check_wcag_contrast()
    check_sub2api_fragment()
    check_clean_room()
    print('ALL QUALITY GATES PASSED')
