#!/usr/bin/env python3
"""Zero-dependency generator for Taha Arefi's Blue x Red Chromatic Glitch Repo Bento SVGs (Light & Dark)."""

import html
import json
import os
import urllib.request
from datetime import datetime, timezone

OWNER = os.environ.get("GITHUB_PROFILE_OWNER", "thaarfknight-star")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

REPOS = [
    ("nodera", "v1.35.0", "TypeScript", "2D/3D CAD & offline AI CCTV designer"),
    ("nexora", "v2.4.1", "Rust", "Windows Dynamic Island & Persian subs"),
    ("notera", "v0.12.1", "JavaScript", "Offline OneNote-like desktop notes app"),
    ("FlickCut", "Rust + React", "Rust", "Gaming recorder & auto highlight editor"),
    ("LagSlice", "Rust", "Rust", "Adaptive RTMP relay & stream optimizer"),
    ("ReChat", "Rust + TS", "Rust", "Kick chat & goal overlays for Meld"),
    ("DownBolt", "Rust", "Rust", "Multi-segment desktop download manager"),
    ("NerkhCheck", "Kotlin", "Kotlin", "Live USD, gold & crypto in Toman (RTL)"),
    ("TahaAiVisualizer", "Python", "Python", "9-mode PySide6 real-time audio visualizer"),
]


def gh_get(url):
    headers = {
        "User-Agent": "thaarfknight-star-profile-generator",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_latest_nodera():
    try:
        rel = gh_get(f"https://api.github.com/repos/{OWNER}/nodera/releases/latest")
        if rel.get("tag_name"):
            return rel["tag_name"]
    except Exception:
        pass
    return "v1.35.0"


def esc(s):
    return html.escape(str(s), quote=True)


def render_repos_svg(nodera_ver, theme="dark"):
    is_light = theme == "light"
    bg = "#f1f5fb" if is_light else "#05070d"
    card = "#ffffff" if is_light else "#0b101c"
    sub = "#f8fafc" if is_light else "#060a14"
    border = "#cbd5e1" if is_light else "#1e293b"
    blue = "#0066ee" if is_light else "#00d4ff"
    red = "#e11d48" if is_light else "#ff1e56"
    text_strong = "#020617" if is_light else "#ffffff"
    muted = "#475569" if is_light else "#94a3b8"
    lang_col = "#0369a1" if is_light else "#7dd3fc"

    cards = []
    for i, (name, ver, lang, desc) in enumerate(REPOS):
        if name == "nodera":
            ver = nodera_ver
        col = i % 3
        row = i // 3
        x = 28 + col * 284
        y = 54 + row * 98
        accent = blue if i % 2 == 0 else red
        cards.append(f"""  <rect x="{x}" y="{y}" width="272" height="86" rx="12" fill="{sub}" stroke="{border}"/>
  <text x="{x + 14}" y="{y + 26}" font-family="Inter, Segoe UI, sans-serif" font-size="14.5" font-weight="700" fill="{text_strong}">{esc(name)}</text>
  <rect x="{x + 188}" y="{y + 11}" width="72" height="20" rx="10" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.45"/>
  <text x="{x + 224}" y="{y + 24}" text-anchor="middle" font-family="JetBrains Mono, Consolas, monospace" font-size="9.5" font-weight="700" fill="{text_strong}">{esc(ver)}</text>
  <text x="{x + 14}" y="{y + 49}" font-family="Inter, Segoe UI, sans-serif" font-size="11" fill="{muted}">{esc(desc)}</text>
  <text x="{x + 14}" y="{y + 71}" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{lang_col}">{esc(lang)}</text>
  <text x="{x + 258}" y="{y + 71}" text-anchor="end" font-family="JetBrains Mono, Consolas, monospace" font-size="10" font-weight="700" fill="{red}">GitHub ↗</text>""")

    cards_svg = "\n".join(cards)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="364" viewBox="0 0 900 364" fill="none">
  <rect width="900" height="364" rx="20" fill="{bg}"/>
  <rect x="14" y="14" width="872" height="336" rx="16" fill="{card}" stroke="{border}" stroke-width="1.2"/>
  <text x="30" y="38" font-family="JetBrains Mono, Consolas, monospace" font-size="11" font-weight="700" fill="{blue}">// PUBLIC REPOSITORIES (@thaarfknight-star)</text>
  <text x="870" y="38" text-anchor="end" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{red}">RUST · TAURI v2 · TS · REACT · KOTLIN · PYTHON · {updated}</text>
{cards_svg}
</svg>
"""


def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    nodera_ver = fetch_latest_nodera()
    for theme in ("dark", "light"):
        fname = f"repos-{theme}.svg"
        content = render_repos_svg(nodera_ver, theme)
        with open(os.path.join(ASSETS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Generated {fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
