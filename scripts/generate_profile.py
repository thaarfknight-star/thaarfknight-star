#!/usr/bin/env python3
"""Zero-dependency generator for Taha Arefi's Blue x Red Chromatic Glitch GitHub Profile SVGs (Light & Dark)."""

import html
import json
import os
import urllib.request
from datetime import datetime, timezone

OWNER = os.environ.get("GITHUB_PROFILE_OWNER", "thaarfknight-star")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

ASCII_LIGHT = ["                      ;i11i                :", "                 ;fG@#W%BB%Mf              :", "               ;8WBBBBB@@@@@BG             :", "              fWBBBB%WWWWW%BB%G1           :", "             G@@BW#8:0G|0GG8#B@M;         ::", "            ;BB%#B#/00+G0/GG8W@@L        :::", "            G@%fff=ff1ff=fC10@@@C         ::", "            0@#%f0ff@ff0ff@C00@B;       : ::", "            ;B%%$MW<%%$MB<WW$W@M        ::::", "            iW%>MM%W%>MM%BW>WW%i       ::;;;", "            CC#Gt*ff#0t*###8@*%%      :::::;", "::          1:GG|tf:00|t#:88|@%:    ::::;;;;", "::::        iiC+CC/G#+##/W8+88/M : :::;;;;;;", ":::::       :#1CC=GG1##=WW188=M:  ::::;;;;;;", ":::::      : G%%0@8@000M@@880WC :::::;;;;;;;", ":::::::  :::::#$@@<80$MM<@8$WW ;::;;;;;;;;;;", ";;:::::::::;; fB%%MM>8@%WW>BB1 ;;;;;;;;;;;;;", ";;;:::;;;;;;; i#%BB#88*@W#BBMfi;;;;;;;;;;;;;", ";;;;;;;        CMW%BB%BBBB%%Gtf1i;;;;;;;;;;i", ";;:            ;8#@MWWWWMMW#t;11t1i;;::;;;ii", "              ; 1@@008888MMt 11;;i;;;;:::;;;", "            ;fCf:1C88008@01it0Gf1;i;;:;   : ", "           1ft1t1i:1G@88L tGGftffti::;:   ; ", "                ;i11:L8f1fft1ii;;;;::;:  ;; ", "                   ;: 1i1i;;;;;;;:::;:   i; ", "                     ;i  ::;;;::   ::   :i:;"]
ASCII_DARK = ["                        .                   ", "                  ,,,::......               ", "                .,,..,       .              ", "               ..   .:;::;,   .             ", "                 :1L:CG|GGGLt               ", "               .t 1/CC+GG/GGL:              ", "              ,@##=@#1@@=@01Ct              ", "              1,#0@@@#@0@@@0C0              ", "              ::$;:<..$i  ::$:              ", "            :,:>;;%:.>ii  :>::              ", "            ;;#G#*@@#CM*11#Cf*;;            ", "            .:GG|#@:CC|M1:CC|f;:            ", "              8+00/G1+11/:L+LL/;            ", "             :180=GG111=::1LL=;             ", "              ;;0fL@CC0it@ff0,              ", "               $ff<LC$ii<tf$,,              ", "              ...%ii>ff%;;>.                ", "             ,,i,  #ff*f;#                  ", "        .,,::; .t:. ...   ,.                ", "   .,:::::,,::, ,fti;::;;i;                 ", ",::::,,,,,,:::.  :LCLLLfft,                 ", ":,....,.,,,:.     :fCCCLf:                  ", ".  .,..,.,.         ifLL:                   ", "    ....,....        ,f,                    ", "    ...........                             ", "    .............                           "]

FALLBACK_REPOS = [
    ("nodera", "v1.35.0", "TypeScript", "2D/3D CAD & offline local-AI CCTV / network designer (<10 MB)."),
    ("nexora", "v2.4.1", "Rust", "Windows 10/11 floating Dynamic Island & offline Persian subtitles."),
    ("notera", "v0.12.1", "JavaScript", "Fast offline-first OneNote-like lecture notes desktop app (SQLite FTS5)."),
    ("FlickCut", "Rust + React", "Rust", "Gaming screen recorder with automatic clutch/kill highlight editing."),
    ("LagSlice", "Rust", "Rust", "Adaptive RTMP relay & live stream optimizer for Windows."),
    ("ReChat", "Rust + TS", "Rust", "Kick live chat & Donofa/MasterStream/Telelivee overlays for Meld Studio."),
    ("DownBolt", "Rust", "Rust", "Resilient multi-segment desktop download manager with auto-resume."),
    ("NerkhCheck", "Kotlin", "Kotlin", "Android app for live USD, gold, coin & crypto prices in Toman (RTL)."),
    ("TahaAiVisualizer", "Python", "Python", "Real-time 9-mode PySide6 audio visualizer with system audio loopback."),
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


def fetch_profile_stats():
    stats = {
        "public_repos": 9,
        "followers": 1,
        "nodera_ver": "v1.35.0",
        "bio": "Software &amp; Web Developer at Imen Ara Sorena | Streamer on Kick | Rust + Tauri v2 &amp; Offline AI",
    }
    try:
        user = gh_get(f"https://api.github.com/users/{OWNER}")
        if isinstance(user.get("public_repos"), int):
            stats["public_repos"] = user["public_repos"]
        if isinstance(user.get("followers"), int):
            stats["followers"] = user["followers"]
    except Exception:
        pass
    try:
        rel = gh_get(f"https://api.github.com/repos/{OWNER}/nodera/releases/latest")
        if rel.get("tag_name"):
            stats["nodera_ver"] = rel["tag_name"]
    except Exception:
        pass
    return stats


def esc(s):
    return html.escape(str(s), quote=True)


def render_hero_svg(stats, theme="dark"):
    is_light = theme == "light"
    bg = "#f1f5fb" if is_light else "#05070d"
    card = "#ffffff" if is_light else "#0b101c"
    sub = "#f1f5f9" if is_light else "#060912"
    border = "#cbd5e1" if is_light else "#1e293b"
    blue = "#0066ee" if is_light else "#00d4ff"
    red = "#e11d48" if is_light else "#ff1e56"
    text_strong = "#020617" if is_light else "#ffffff"
    text_body = "#334155" if is_light else "#cbd5e1"
    muted = "#64748b" if is_light else "#94a3b8"
    ascii_ink = "#1e293b" if is_light else "#cbd5e1"
    ascii_lines = ASCII_LIGHT if is_light else ASCII_DARK
    mode_tag = "REDACTED · LIGHT" if is_light else "REDACTED · DARK"

    ascii_svg_rows = []
    for idx, line in enumerate(ascii_lines):
        y = 56 + idx * 8.2
        ascii_svg_rows.append(
            f'<text x="688" y="{y:.1f}" font-family="JetBrains Mono, Consolas, monospace" '
            f'font-size="7.2" font-weight="700" fill="{ascii_ink}" xml:space="preserve">{esc(line)}</text>'
        )
    ascii_block = "\n    ".join(ascii_svg_rows)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="310" viewBox="0 0 900 310" fill="none">
  <defs>
    <linearGradient id="accentGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{blue}"/>
      <stop offset="100%" stop-color="{red}"/>
    </linearGradient>
    <linearGradient id="scanBeam" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{blue}" stop-opacity="0"/>
      <stop offset="45%" stop-color="{blue}" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="{red}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{red}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="asciiClip">
      <rect x="652" y="42" width="218" height="218" rx="14"/>
    </clipPath>
    <style>
      @keyframes vGlitchBlue {{
        0%, 74%, 100% {{ transform: translateY(-2.5px); }}
        78% {{ transform: translateY(-6px); }}
        84% {{ transform: translateY(3px); }}
        90% {{ transform: translateY(-4px); }}
      }}
      @keyframes vGlitchRed {{
        0%, 70%, 100% {{ transform: translateY(2.5px); }}
        75% {{ transform: translateY(6px); }}
        82% {{ transform: translateY(-3px); }}
        89% {{ transform: translateY(4px); }}
      }}
      @keyframes cyberScan {{
        0% {{ transform: translateY(0px); }}
        100% {{ transform: translateY(220px); }}
      }}
      .g-blue {{ animation: vGlitchBlue 2.6s infinite steps(2, end); }}
      .g-red {{ animation: vGlitchRed 2.1s infinite steps(2, end); }}
      .scan-bar {{ animation: cyberScan 2.8s linear infinite; }}
    </style>
  </defs>

  <rect width="900" height="310" rx="20" fill="{bg}"/>
  <!-- Left Hero Bento Card -->
  <rect x="14" y="14" width="604" height="282" rx="16" fill="{card}" stroke="{border}" stroke-width="1.2"/>
  <text x="36" y="42" font-family="JetBrains Mono, Consolas, monospace" font-size="11" font-weight="700" fill="{blue}">// DEVELOPER PROFILE</text>
  <text x="415" y="42" font-family="JetBrains Mono, Consolas, monospace" font-size="11" font-weight="700" fill="{red}">BLUE × RED VERTICAL GLITCH</text>

  <!-- Vertical Chromatic Glitch Name -->
  <text x="36" y="102" class="g-blue" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="46" font-weight="800" fill="{blue}" opacity="0.88">Taha Arefi</text>
  <text x="36" y="102" class="g-red" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="46" font-weight="800" fill="{red}" opacity="0.88">Taha Arefi</text>
  <text x="36" y="102" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="46" font-weight="800" fill="{text_strong}">Taha Arefi</text>

  <text x="36" y="130" font-family="JetBrains Mono, Consolas, monospace" font-size="13.5" font-weight="700" fill="{blue}">@thaarfknight-star</text>
  <rect x="198" y="114" width="234" height="22" rx="11" fill="{red}" fill-opacity="0.14" stroke="{red}" stroke-opacity="0.45"/>
  <text x="212" y="129" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{red}">● Open to Freelance (Remote)</text>

  <text x="36" y="160" font-family="Inter, Segoe UI, sans-serif" font-size="13" fill="{text_body}">Software &amp; Web Developer at Imen Ara Sorena · Streamer on Kick (@TahdiGg)</text>
  <text x="36" y="180" font-family="Inter, Segoe UI, sans-serif" font-size="13" fill="{text_body}">Building fast native Rust + Tauri v2 desktop apps, offline AI &amp; modern web UI.</text>

  <!-- KPI Row -->
  <rect x="36" y="204" width="174" height="68" rx="12" fill="{sub}" stroke="{border}"/>
  <text x="52" y="236" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="24" font-weight="800" fill="{blue}">{stats["public_repos"]}</text>
  <text x="52" y="256" font-family="Inter, Segoe UI, sans-serif" font-size="11.5" fill="{muted}">Public Repos</text>

  <rect x="224" y="204" width="174" height="68" rx="12" fill="{sub}" stroke="{border}"/>
  <text x="240" y="236" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="24" font-weight="800" fill="url(#accentGrad)">{esc(stats["nodera_ver"])}</text>
  <text x="240" y="256" font-family="Inter, Segoe UI, sans-serif" font-size="11.5" fill="{muted}">Latest Nodera</text>

  <rect x="412" y="204" width="182" height="68" rx="12" fill="{sub}" stroke="{border}"/>
  <text x="428" y="236" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="24" font-weight="800" fill="{red}">{stats["followers"]}</text>
  <text x="428" y="256" font-family="Inter, Segoe UI, sans-serif" font-size="11.5" fill="{muted}">GitHub Followers · Click for Live</text>

  <!-- Right 1:1 Censored ASCII Identity Card -->
  <rect x="632" y="14" width="254" height="282" rx="16" fill="{card}" stroke="{border}" stroke-width="1.2"/>
  <text x="652" y="34" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{blue}">// ASCII IDENTITY</text>
  <text x="790" y="34" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{red}">CYBER SCAN</text>

  <rect x="652" y="42" width="218" height="218" rx="14" fill="{sub}" stroke="{blue}" stroke-opacity="0.55" stroke-width="1.4"/>
  <g clip-path="url(#asciiClip)">
    {ascii_block}
    <rect class="scan-bar" x="652" y="20" width="218" height="32" fill="url(#scanBeam)"/>
  </g>
  <rect x="662" y="234" width="118" height="19" rx="6" fill="#050811" fill-opacity="0.82" stroke="{blue}" stroke-opacity="0.5"/>
  <text x="670" y="247" font-family="JetBrains Mono, Consolas, monospace" font-size="9.5" font-weight="700" fill="#f8fafc">{mode_tag}</text>
  <text x="652" y="281" font-family="JetBrains Mono, Consolas, monospace" font-size="10" font-weight="700" fill="{muted}">↗ Click card for Live Hover Face-ID</text>
</svg>
"""


def render_repos_svg(stats, theme="dark"):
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
    for i, (name, ver, lang, desc) in enumerate(FALLBACK_REPOS):
        if name == "nodera":
            ver = stats["nodera_ver"]
        col = i % 3
        row = i // 3
        x = 30 + col * 284
        y = 54 + row * 98
        short_desc = desc if len(desc) <= 46 else desc[:44].rstrip() + "…"
        accent = blue if i % 2 == 0 else red
        cards.append(f"""  <rect x="{x}" y="{y}" width="272" height="86" rx="12" fill="{sub}" stroke="{border}"/>
  <text x="{x + 14}" y="{y + 26}" font-family="Space Grotesk, Segoe UI, sans-serif" font-size="15.5" font-weight="700" fill="{text_strong}">{esc(name)}</text>
  <rect x="{x + 190}" y="{y + 11}" width="70" height="20" rx="10" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.45"/>
  <text x="{x + 225}" y="{y + 24}" text-anchor="middle" font-family="JetBrains Mono, Consolas, monospace" font-size="9.5" font-weight="700" fill="{text_strong}">{esc(ver)}</text>
  <text x="{x + 14}" y="{y + 49}" font-family="Inter, Segoe UI, sans-serif" font-size="10.8" fill="{muted}">{esc(short_desc)}</text>
  <text x="{x + 14}" y="{y + 71}" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{lang_col}">{esc(lang)}</text>
  <text x="{x + 258}" y="{y + 71}" text-anchor="end" font-family="JetBrains Mono, Consolas, monospace" font-size="10" font-weight="700" fill="{red}">GitHub ↗</text>""")

    cards_svg = "\n".join(cards)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="366" viewBox="0 0 900 366" fill="none">
  <rect width="900" height="366" rx="20" fill="{bg}"/>
  <rect x="14" y="14" width="872" height="338" rx="16" fill="{card}" stroke="{border}" stroke-width="1.2"/>
  <text x="32" y="38" font-family="JetBrains Mono, Consolas, monospace" font-size="11" font-weight="700" fill="{blue}">// PUBLIC REPOSITORIES (@thaarfknight-star)</text>
  <text x="868" y="38" text-anchor="end" font-family="JetBrains Mono, Consolas, monospace" font-size="10.5" font-weight="700" fill="{red}">RUST · TAURI v2 · TS · REACT · KOTLIN · PYTHON · {updated}</text>
{cards_svg}
</svg>
"""


def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    stats = fetch_profile_stats()
    outputs = {
        "hero-dark.svg": render_hero_svg(stats, "dark"),
        "hero-light.svg": render_hero_svg(stats, "light"),
        "repos-dark.svg": render_repos_svg(stats, "dark"),
        "repos-light.svg": render_repos_svg(stats, "light"),
    }
    for fname, content in outputs.items():
        path = os.path.join(ASSETS_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Generated {fname} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
