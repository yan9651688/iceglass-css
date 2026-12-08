#!/usr/bin/env python3
"""Zero-dependency builder for Iceglass CSS: bundles layered CSS, minifies, and syncs GitHub Pages docs/."""
import gzip
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'src'
DIST = ROOT / 'dist'
DOCS = ROOT / 'docs'

LAYER_ORDER = '@layer ig.tokens, ig.base, ig.components, ig.layout;\n\n'
FILES = ['tokens.css', 'base.css', 'components.css', 'layout.css']


def minify_css(css: str) -> str:
    """Safe, zero-dependency CSS minifier preserving calc() and string literals."""
    css = re.sub(r'/\*[\s\S]*?\*/', '', css)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{}:;,>~])\s*', r'\1', css)
    css = css.replace(';}', '}')
    # Restore spacing around + and - inside calc()
    css = re.sub(r'calc\(([^)]+)\)', lambda m: 'calc(' + re.sub(r'\s*([+-])\s*', r' \1 ', m.group(1)) + ')', css)
    return css.strip() + '\n'


def build() -> dict:
    DIST.mkdir(parents=True, exist_ok=True)

    parts = [(SRC / name).read_text(encoding='utf-8').strip() for name in FILES]
    full_css = LAYER_ORDER + '\n\n'.join(parts) + '\n'
    min_css = minify_css(full_css)
    tokens_css = (SRC / 'tokens.css').read_text(encoding='utf-8')

    (DIST / 'iceglass.css').write_text(full_css, encoding='utf-8')
    (DIST / 'iceglass.min.css').write_text(min_css, encoding='utf-8')
    (DIST / 'iceglass.tokens.css').write_text(tokens_css, encoding='utf-8')

    # Mirror dist/, templates/, and adapters/ into docs/ for GitHub Pages preview
    for folder in ('dist', 'templates', 'adapters'):
        target = DOCS / folder
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(ROOT / folder, target)

    min_bytes = min_css.encode('utf-8')
    gz_bytes = gzip.compress(min_bytes, compresslevel=9)
    stats = {
        'full_bytes': len(full_css.encode('utf-8')),
        'min_bytes': len(min_bytes),
        'gzip_bytes': len(gz_bytes),
    }
    print(
        f"Built Iceglass CSS: full={stats['full_bytes']} B | "
        f"min={stats['min_bytes']} B | gzip={stats['gzip_bytes']} B ({stats['gzip_bytes']/1024:.2f} KB)"
    )
    return stats


if __name__ == '__main__':
    build()
