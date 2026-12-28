#!/usr/bin/env python3
"""
Generates Notera Dark Edition Developer Notebook SVG cards for @thaarfknight-star
using live GitHub REST API data (zero external dependencies).
"""

import json
import os
import re
import subprocess
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html import escape
from pathlib import Path

OWNER = os.environ.get("GITHUB_PROFILE_OWNER", "thaarfknight-star")
ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"


def resolve_token() -> str:
    env_tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if env_tok:
        return env_tok
    try:
        remote = subprocess.check_output(
            ["git", "-C", str(ROOT), "remote", "get-url", "origin"], text=True
        ).strip()
        m = re.search(r"https://(?:[^@]+:)?([^@]+)@github\.com/", remote)
        if m:
            return m.group(1)
    except Exception:
        pass
    return ""


TOKEN = resolve_token()


def gh_get(path: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": UA,
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(f"https://api.github.com{path}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_latest_tag(repo_name: str, fallback: str) -> str:
    try:
        rel = gh_get(f"/repos/{OWNER}/{repo_name}/releases/latest")
        if rel.get("tag_name"):
            return str(rel["tag_name"])
    except Exception:
        pass
    try:
        tags = gh_get(f"/repos/{OWNER}/{repo_name}/tags?per_page=1")
        if tags and tags[0].get("name"):
            return str(tags[0]["name"])
    except Exception:
        pass
    return fallback


def fetch_profile_metrics():
    user = gh_get(f"/users/{OWNER}")
    repos = gh_get(f"/users/{OWNER}/repos?per_page=100&type=owner&sort=updated")
    public_repos = [r for r in repos if not r.get("fork") and r.get("name", "").lower() != OWNER.lower()]

    repo_map = {r["name"].lower(): r for r in public_repos}
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in public_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in public_repos)

    # Aggregate real language bytes across owned repos
    lang_totals: dict[str, int] = {}
    for r in public_repos[:12]:
        try:
            langs = gh_get(f"/repos/{OWNER}/{r['name']}/languages")
            for k, v in langs.items():
                if k in ("HTML", "CSS", "Shell", "Batchfile", "PowerShell"):
                    continue
                lang_totals[k] = lang_totals.get(k, 0) + int(v)
        except Exception:
            pass

    total_bytes = sum(lang_totals.values()) or 1
    top_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)[:4]
    lang_pcts = [(k, round(v * 100.0 / total_bytes, 1)) for k, v in top_langs]
    if not lang_pcts:
        lang_pcts = [("Rust", 48.0), ("TypeScript", 31.0), ("Python", 13.0), ("Kotlin", 8.0)]

    flagship = [
        {
            "name": "Nodera",
            "repo": "nodera",
            "tag": get_latest_tag("nodera", "v1.35.0"),
            "subtitle": "2D/3D CAD & Offline Local-AI CCTV / Network Designer (<10 MB)",
            "desc": "Clean-room Rust + Tauri v2 alternative to Visio with ray-casting camera AI, 3D WebGL viewport, and branded Excel/PDF BOM exports.",
            "tags": ["Rust", "Tauri v2", "TypeScript", "WebGL", "Local AI"],
            "stars": int(repo_map.get("nodera", {}).get("stargazers_count", 0)),
            "status": "Active Development",
            "dot": "#22c55e",
            "pill_bg": "#1d4ed8",
        },
        {
            "name": "Nexora",
            "repo": "nexora",
            "tag": get_latest_tag("nexora", "v2.4.1"),
            "subtitle": "Windows 10/11 Floating Dynamic Island & Live EN→FA Subtitles",
            "desc": "Modular floating desktop companion with live media controls, CPU/GPU telemetry, adaptive themes, and offline Persian subtitling.",
            "tags": ["Rust", "Tauri v2", "React", "Win32", "AI Subtitles"],
            "stars": int(repo_map.get("nexora", {}).get("stargazers_count", 0)),
            "status": "Stable Release",
            "dot": "#38bdf8",
            "pill_bg": "#2563eb",
        },
        {
            "name": "Notera",
            "repo": "notera",
            "tag": get_latest_tag("notera", "v0.12.1"),
            "subtitle": "Fast Offline-First OneNote-Like Desktop Notes App",
            "desc": "Multi-notebook lecture & dev notes workspace powered by SQLite FTS5 instant search, rich editing, OCR/PDF import, and 4-OS CI releases.",
            "tags": ["Rust", "Tauri v2", "SQLite FTS5", "React", "Cross-OS"],
            "stars": int(repo_map.get("notera", {}).get("stargazers_count", 0)),
            "status": "Active Maintenance",
            "dot": "#a78bfa",
            "pill_bg": "#3b82f6",
        },
    ]

    return {
        "name": user.get("name") or "Taha Arefi",
        "login": user.get("login") or OWNER,
        "repo_count": len(public_repos),
        "followers": int(user.get("followers", 0)),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "flagship": flagship,
        "lang_pcts": lang_pcts,
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }


def render_header_svg(data: dict) -> str:
    repo_count = data["repo_count"]
    return f'''<svg width="860" height="84" viewBox="0 0 860 84" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hdrBg" x1="0" y1="0" x2="860" y2="84" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="55%" stop-color="#131c31"/>
      <stop offset="100%" stop-color="#0d1929"/>
    </linearGradient>
    <linearGradient id="logoGrad" x1="0" y1="0" x2="40" y2="40" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#2563eb"/>
      <stop offset="100%" stop-color="#06b6d4"/>
    </linearGradient>
    <linearGradient id="topAccent" x1="0" y1="0" x2="860" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#2563eb"/>
      <stop offset="50%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#8b5cf6"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="858" height="82" rx="14" fill="url(#hdrBg)" stroke="#24324a" stroke-width="1.2"/>
  <rect x="20" y="1" width="820" height="2" rx="1" fill="url(#topAccent)" opacity="0.85"/>

  <!-- Notera N Badge -->
  <rect x="20" y="21" width="42" height="42" rx="11" fill="url(#logoGrad)"/>
  <text x="41" y="49" text-anchor="middle" fill="#ffffff" font-family="'Segoe UI', Inter, Arial, sans-serif" font-size="22" font-weight="800">N</text>

  <!-- Identity -->
  <text x="76" y="39" fill="#f8fafc" font-family="'Segoe UI', Inter, Arial, sans-serif" font-size="17" font-weight="700">{escape(data["name"])}</text>
  <text x="174" y="39" fill="#60a5fa" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" font-weight="600">@{escape(data["login"])}</text>
  <text x="76" y="59" fill="#94a3b8" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" letter-spacing="0.6">NOTERA // DARK EDITION · DEVELOPER NOTEBOOK</text>

  <!-- Search Pill (Ctrl+K) -->
  <rect x="392" y="24" width="270" height="36" rx="10" fill="#0b1220" stroke="#26354d" stroke-width="1"/>
  <text x="410" y="46" fill="#64748b" font-family="'Segoe UI', Inter, Arial, sans-serif" font-size="12">⌕  Explore {repo_count} Open-Source Apps</text>
  <rect x="606" y="32" width="44" height="20" rx="5" fill="#172033" stroke="#2d3f5e" stroke-width="0.9"/>
  <text x="628" y="45" text-anchor="middle" fill="#94a3b8" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5">Ctrl+K</text>

  <!-- Status Pill -->
  <rect x="680" y="24" width="158" height="36" rx="18" fill="#0d2820" stroke="#15803d" stroke-width="1"/>
  <circle cx="699" cy="42" r="4.5" fill="#22c55e"/>
  <text x="711" y="46" fill="#86efac" font-family="'Segoe UI', Inter, Arial, sans-serif" font-size="11.5" font-weight="600">Open to Freelance</text>
</svg>
'''


def render_workspace_svg(data: dict) -> str:
    # Sidebar items
    sidebar_sections = [
        ("FLAGSHIP", [("Nodera", True, "#38bdf8"), ("Nexora", False, "#60a5fa"), ("Notera", False, "#a78bfa")]),
        ("CREATOR TOOLS", [("FlickCut", False, "#f59e0b"), ("LagSlice", False, "#38bdf8"), ("ReChat", False, "#22c55e")]),
        ("UTILITIES", [("DownBolt", False, "#60a5fa"), ("NerkhCheck", False, "#34d399"), ("TahaAiVisualizer", False, "#c084fc")]),
    ]

    sb_svg = []
    y = 48
    for sec_title, items in sidebar_sections:
        sb_svg.append(
            f'<text x="32" y="{y}" fill="#64748b" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="9.5" font-weight="700" letter-spacing="0.9">{sec_title}</text>'
        )
        y += 12
        for label, active, dot_col in items:
            if active:
                sb_svg.append(
                    f'<rect x="22" y="{y - 4}" width="192" height="26" rx="7" fill="#172554" stroke="#2563eb" stroke-width="1"/>'
                )
            sb_svg.append(f'<circle cx="37" cy="{y + 9}" r="3.2" fill="{dot_col}"/>')
            txt_col = "#f8fafc" if active else "#cbd5e1"
            fw = "700" if active else "500"
            sb_svg.append(
                f'<text x="48" y="{y + 13}" fill="{txt_col}" font-family="\'Segoe UI\', Inter, Arial, sans-serif" font-size="12" font-weight="{fw}">{escape(label)}</text>'
            )
            y += 28
        y += 10

    # Sidebar Tags
    tags = ["#Rust", "#Tauri-v2", "#TypeScript", "#React", "#Python", "#Kotlin"]
    sb_svg.append(
        f'<text x="32" y="{y + 2}" fill="#64748b" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="9.5" font-weight="700" letter-spacing="0.9">TAGS</text>'
    )
    tx, ty = 24, y + 14
    for tag in tags:
        tw = max(56, len(tag) * 7 + 16)
        if tx + tw > 214:
            tx = 24
            ty += 26
        sb_svg.append(
            f'<rect x="{tx}" y="{ty}" width="{tw}" height="21" rx="6" fill="#111c33" stroke="#1e3a5f" stroke-width="1"/>'
        )
        sb_svg.append(
            f'<text x="{tx + tw / 2}" y="{ty + 14}" text-anchor="middle" fill="#7dd3fc" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="10">{escape(tag)}</text>'
        )
        tx += tw + 6

    # Right Main Note Cards (3 flagship projects)
    cards_svg = []
    cy = 20
    for proj in data["flagship"]:
        card_h = 122
        cards_svg.append(
            f'<rect x="242" y="{cy}" width="598" height="{card_h}" rx="12" fill="#11192a" stroke="#24324a" stroke-width="1.1"/>'
        )
        # Title & Version Pill
        cards_svg.append(
            f'<text x="262" y="{cy + 28}" fill="#f8fafc" font-family="\'Segoe UI\', Inter, Arial, sans-serif" font-size="16" font-weight="700">{escape(proj["name"])}</text>'
        )
        tag_text = escape(proj["tag"])
        pill_w = max(58, len(tag_text) * 8 + 18)
        pill_x = 822 - pill_w
        cards_svg.append(
            f'<rect x="{pill_x}" y="{cy + 13}" width="{pill_w}" height="22" rx="11" fill="{proj["pill_bg"]}"/>'
        )
        cards_svg.append(
            f'<text x="{pill_x + pill_w / 2}" y="{cy + 28}" text-anchor="middle" fill="#ffffff" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="10.5" font-weight="700">{tag_text}</text>'
        )

        # Subtitle & Description
        cards_svg.append(
            f'<text x="262" y="{cy + 48}" fill="#93c5fd" font-family="\'Segoe UI\', Inter, Arial, sans-serif" font-size="11.5" font-weight="600">{escape(proj["subtitle"])}</text>'
        )
        # Wrap description cleanly into 1 concise line
        desc = proj["desc"]
        if len(desc) > 96:
            desc = desc[:93].rsplit(" ", 1)[0] + "..."
        cards_svg.append(
            f'<text x="262" y="{cy + 67}" fill="#94a3b8" font-family="\'Segoe UI\', Inter, Arial, sans-serif" font-size="11">{escape(desc)}</text>'
        )

        # Tech Pills
        px = 262
        py = cy + 79
        for t in proj["tags"]:
            pw = max(46, len(t) * 6.8 + 16)
            cards_svg.append(
                f'<rect x="{px}" y="{py}" width="{pw:.0f}" height="20" rx="5" fill="#172033" stroke="#2d3f5e" stroke-width="0.9"/>'
            )
            cards_svg.append(
                f'<text x="{px + pw / 2:.1f}" y="{py + 13.5}" text-anchor="middle" fill="#cbd5e1" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="9.5">{escape(t)}</text>'
            )
            px += pw + 7

        # Footer Status Dot
        cards_svg.append(f'<circle cx="266" cy="{cy + 111}" r="3" fill="{proj["dot"]}"/>')
        cards_svg.append(
            f'<text x="275" y="{cy + 114}" fill="#64748b" font-family="\'Segoe UI\', Inter, Arial, sans-serif" font-size="10">{escape(proj["status"])} · github.com/{escape(data["login"])}/{escape(proj["repo"])}</text>'
        )
        cy += card_h + 14

    return f'''<svg width="860" height="434" viewBox="0 0 860 434" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="858" height="432" rx="14" fill="#0b1120" stroke="#24324a" stroke-width="1.2"/>

  <!-- Left Notebook Sidebar Panel -->
  <rect x="12" y="12" width="214" height="410" rx="10" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>
  <text x="32" y="31" fill="#e2e8f0" font-family="'Segoe UI', Inter, Arial, sans-serif" font-size="11" font-weight="700" letter-spacing="0.5">NOTEBOOKS</text>
  <line x1="24" y1="38" x2="214" y2="38" stroke="#1e293b" stroke-width="1"/>
  {"".join(sb_svg)}

  <!-- Right Main Note Cards -->
  {"".join(cards_svg)}
</svg>
'''


def render_activity_svg(data: dict) -> str:
    lang_colors = {
        "Rust": "#38bdf8",
        "TypeScript": "#3b82f6",
        "JavaScript": "#60a5fa",
        "Python": "#8b5cf6",
        "Kotlin": "#a78bfa",
        "C++": "#22d3ee",
    }

    # Build stacked horizontal language bar
    bar_x = 24
    bar_y = 54
    bar_w = 500
    bar_h = 12
    segs = []
    legend = []
    cur_x = bar_x
    lx = bar_x
    for idx, (lang, pct) in enumerate(data["lang_pcts"]):
        col = lang_colors.get(lang, "#60a5fa")
        seg_w = max(8, bar_w * (pct / 100.0))
        if idx == len(data["lang_pcts"]) - 1:
            seg_w = max(8, (bar_x + bar_w) - cur_x)
        rx = 6 if idx == 0 or idx == len(data["lang_pcts"]) - 1 else 0
        segs.append(f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" rx="{rx}" fill="{col}"/>')
        cur_x += seg_w

        legend.append(f'<circle cx="{lx + 4}" cy="84" r="4" fill="{col}"/>')
        legend.append(
            f'<text x="{lx + 13}" y="88" fill="#cbd5e1" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="11">{escape(lang)} {pct:.1f}%</text>'
        )
        lx += max(108, len(f"{lang} {pct:.1f}%") * 7.4 + 22)

    # Decorative cobalt-cyan equalizer bars on the right-bottom representing live telemetry
    eq_heights = [22, 36, 28, 48, 40, 54, 34, 46, 58, 30, 44, 52, 38, 26, 42, 50, 32, 46, 36, 24]
    eq_bars = []
    ex = 24
    for i, h in enumerate(eq_heights):
        col = "#38bdf8" if i % 3 == 0 else ("#3b82f6" if i % 3 == 1 else "#8b5cf6")
        eq_bars.append(
            f'<rect x="{ex}" y="{144 - h}" width="18" height="{h}" rx="3.5" fill="{col}" opacity="0.88"/>'
        )
        ex += 25

    return f'''<svg width="860" height="164" viewBox="0 0 860 164" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="858" height="162" rx="14" fill="#0f172a" stroke="#24324a" stroke-width="1.2"/>

  <text x="24" y="34" fill="#7dd3fc" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="0.8">// LIVE GITHUB TELEMETRY</text>
  <text x="836" y="34" text-anchor="end" fill="#64748b" font-family="'JetBrains Mono', Consolas, monospace" font-size="10">Synced via GitHub Actions · {escape(data["updated_utc"])}</text>

  <!-- Language Bar -->
  <rect x="24" y="54" width="500" height="12" rx="6" fill="#172033"/>
  {"".join(segs)}
  {"".join(legend)}

  <!-- Equalizer Bars -->
  {"".join(eq_bars)}

  <!-- Right Live KPI Column -->
  <rect x="556" y="48" width="280" height="96" rx="10" fill="#11192a" stroke="#1e293b" stroke-width="1"/>
  <text x="574" y="74" fill="#f8fafc" font-family="'Segoe UI', Inter, Arial, sans-serif" font-size="15" font-weight="700">{data["repo_count"]} Open-Source Apps</text>
  <text x="574" y="96" fill="#94a3b8" font-family="'JetBrains Mono', Consolas, monospace" font-size="11">Flagship: Nodera · Nexora · Notera</text>
  <text x="574" y="115" fill="#94a3b8" font-family="'JetBrains Mono', Consolas, monospace" font-size="11">Stars: {data["total_stars"]} · Forks: {data["total_forks"]} · Tehran / Remote</text>
  <text x="574" y="134" fill="#38bdf8" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5">Rust · Tauri v2 · React · Python · Django</text>
</svg>
'''


def main():
    data = fetch_profile_metrics()
    (ASSETS_DIR / "notera-header.svg").write_text(render_header_svg(data), encoding="utf-8")
    (ASSETS_DIR / "notera-workspace.svg").write_text(render_workspace_svg(data), encoding="utf-8")
    (ASSETS_DIR / "notera-activity.svg").write_text(render_activity_svg(data), encoding="utf-8")
    print(f"Generated Notera Dark Edition SVGs for @{data['login']} ({data['repo_count']} repos).")


if __name__ == "__main__":
    main()
