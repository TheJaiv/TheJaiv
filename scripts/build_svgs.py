"""Builds the animated SVGs used in the profile README.

assets/header-{dark,light}.svg        name banner with a typing line
assets/project-<slug>-{dark,light}.svg one card per featured project

Edit LINES or PROJECTS below, then run:  python3 scripts/build_svgs.py
Standard library only. Keep every line true to what is recorded about each project.
"""

import os
from xml.sax.saxutils import escape

NAME = "Jaiv Patel"
LINES = [
    "I build bots and tools people actually use",
    "CricVerse: live on 7-8 Discord servers",
    "Competitive programmer",
    "CSE '30 at IIT (BHU) Varanasi",
]

# slug, title, description lines, stack, highlight, live?, credit
PROJECTS = [
    ("cricverse", "CricVerse",
     ["Ball-by-ball cricket simulation bot for Discord:",
      "T20, ODI and Test, tournaments, drafts, player careers."],
     ["Python", "discord.py", "MongoDB"],
     "Live on 7-8 servers · ~100 active players", True,
     "Started by me, expanded with AI assistance"),
    ("auxicompass", "AuxiCompass",
     ["Offline advisor for loco pilots after an auxiliary",
      "converter failure: physics model plus fault classifier."],
     ["Python", "scikit-learn", "SciPy"],
     "Won 2nd place · Node Quest 2026", False,
     "Built with Claude Code · tested in simulation, assumed loco values"),
    ("lemmageddon", "LEMMAGEDDON",
     ["RL environment for LLM agents: a train-booking world with",
      "a verifier that let 0 of 42,389 cheat attempts through."],
     ["Python", "Reinforcement learning"],
     "Top 10 at Confluentia 2026 · only first-year team", False,
     "Code mostly written with Claude"),
    ("road-to-violet", "Road to Violet",
     ["Daily competitive programming planner built around",
      "the real Codeforces contest calendar."],
     ["JavaScript"],
     "Live at sajax.tech", True,
     "My idea and resources · code mainly by AI"),
    ("cr-election", "CR Election App",
     ["Class representative election app with Google sign-in,",
      "three seats per ballot and a Google Sheets datastore."],
     ["TypeScript", "Google Sheets API", "Vercel"],
     "Ran our class election · 150 voters", False,
     "I did Sheets API, sign-in and hosting · Claude wrote the app"),
    ("hidden-hand", "Hidden Hand bot",
     ["Probability-driven trading bot for a hidden-information",
      "card game, The Quant Club's freshers' strategy event."],
     ["Python"],
     "The Quant Club, IIT (BHU) · Oct 2026", False,
     "Built with AI assistance"),
]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0d1117", border="#30363d", text="#e6edf3", muted="#8b949e",
                 accent="#3fb6a8", chip="#21262d", live="#3fb950"),
    "light": dict(bg="#ffffff", border="#d0d7de", text="#1f2328", muted="#59636e",
                  accent="#03A89E", chip="#eff2f5", live="#1a7f37"),
}


def header_svg(theme):
    t = THEMES[theme]
    W, H = 900, 190
    fs, cw = 19, 11.4        # font size; forced width per character via textLength
    x0, y0 = 48, 132
    type_s, hold_s, erase_s, gap_s = 1.6, 2.4, 0.6, 0.4
    slot = type_s + hold_s + erase_s + gap_s
    total = slot * len(LINES)

    parts = []
    for i, line in enumerate(LINES):
        n, start = len(line), i * slot
        w = n * cw
        steps = [(0.0, 0.0), (start, 0.0)]
        steps += [(start + type_s * k / n, k * cw) for k in range(1, n + 1)]
        steps.append((start + type_s + hold_s, w))
        steps += [(start + type_s + hold_s + erase_s * (n - k) / n, k * cw)
                  for k in range(n - 1, -1, -1)]
        steps.append((total, 0.0))
        kt = ";".join(f"{min(s / total, 1):.5f}" for s, _ in steps)
        widths = ";".join(f"{v:.1f}" for _, v in steps)
        xs = ";".join(f"{x0 + v + 3:.1f}" for _, v in steps)
        parts.append(f"""
  <clipPath id="type{i}"><rect x="{x0}" y="{y0 - 24}" height="34" width="0">
    <animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="discrete"
             keyTimes="{kt}" values="{widths}"/></rect></clipPath>
  <text x="{x0}" y="{y0}" clip-path="url(#type{i})" font-family="{MONO}" font-size="{fs}"
        fill="{t['accent']}" textLength="{w:.1f}" lengthAdjust="spacingAndGlyphs">{escape(line)}</text>
  <g class="blink"><rect y="{y0 - 18}" width="2.5" height="23" fill="{t['text']}" opacity="0">
    <animate attributeName="x" dur="{total}s" repeatCount="indefinite" calcMode="discrete"
             keyTimes="{kt}" values="{xs}"/>
    <animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete"
             keyTimes="0;{start / total:.5f};{(start + slot - gap_s) / total:.5f};1" values="0;1;0;0"/>
  </rect></g>""")

    dots = []
    for gx in range(620, W - 20, 22):
        for gy in range(22, H - 14, 22):
            d = ((gx - 620) // 22 + gy // 22) % 7
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="1.6" fill="{t["accent"]}" opacity="0.12">'
                        f'<animate attributeName="opacity" values="0.08;0.55;0.08" dur="4.2s" '
                        f'begin="{d * 0.6:.1f}s" repeatCount="indefinite"/></circle>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}: {escape(LINES[0])}">
  <style>
    .name {{ animation: rise 0.9s ease-out both; }}
    .bar {{ animation: grow 1.1s 0.3s ease-out both; transform-origin: 48px 0; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
  {''.join(dots)}
  <text class="name" x="46" y="78" font-family="{SANS}" font-size="44" font-weight="700" fill="{t['text']}">{NAME}</text>
  <rect class="bar" x="48" y="92" width="120" height="3" rx="1.5" fill="{t['accent']}"/>
  <g>{''.join(parts)}
  </g>
</svg>
"""


def project_svg(theme, p, index):
    slug, title, desc, stack, highlight, live, credit = p
    t = THEMES[theme]
    W, H = 440, 196
    delay = 0.12 * index

    chips, cx = [], 24
    for s in stack:
        w = 7.2 * len(s) + 18
        chips.append(f'<rect x="{cx}" y="118" width="{w:.0f}" height="22" rx="11" fill="{t["chip"]}"/>'
                     f'<text x="{cx + w / 2:.0f}" y="133" text-anchor="middle" font-size="11.5" '
                     f'fill="{t["muted"]}">{escape(s)}</text>')
        cx += w + 8

    dot, hx = "", 24
    if live:
        dot = (f'<circle cx="29" cy="160" r="4" fill="{t["live"]}"/>'
               f'<circle cx="29" cy="160" r="4" fill="none" stroke="{t["live"]}" stroke-width="1.5">'
               f'<animate attributeName="r" values="4;10" dur="1.8s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values="0.9;0" dur="1.8s" repeatCount="indefinite"/></circle>')
        hx = 42

    desc_svg = "".join(f'<text x="24" y="{74 + 19 * i}" font-size="13" fill="{t["muted"]}">{escape(d)}</text>'
                       for i, d in enumerate(desc))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}: {escape(' '.join(desc))} {escape(highlight)}">
  <style>
    .card {{ animation: up 0.7s {delay:.2f}s ease-out both; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
    .edge {{ animation: edge 0.9s {delay + 0.3:.2f}s ease-out both; transform-origin: 0 20px; }}
    @keyframes edge {{ from {{ transform: scaleY(0); }} to {{ transform: scaleY(1); }} }}
    .shine {{ animation: shine 6s {delay + 1:.2f}s ease-in-out infinite; }}
    @keyframes shine {{ 0%, 70% {{ transform: translateX(-200px); }} 100% {{ transform: translateX({W + 200}px); }} }}
  </style>
  <defs>
    <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{t['accent']}" stop-opacity="0.09"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
    <clipPath id="c"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12"/></clipPath>
  </defs>
  <g class="card" font-family="{SANS}">
    <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>
    <g clip-path="url(#c)"><rect class="shine" x="0" y="0" width="160" height="{H}" fill="url(#g)"/></g>
    <rect class="edge" x="0.5" y="20" width="3" height="{H - 40}" rx="1.5" fill="{t['accent']}"/>
    <text x="24" y="44" font-size="19" font-weight="700" fill="{t['text']}">{escape(title)}</text>
    {desc_svg}
    {''.join(chips)}
    {dot}
    <text x="{hx}" y="164" font-size="12.5" font-weight="600" fill="{t['live'] if live else t['accent']}">{escape(highlight)}</text>
    <text x="24" y="184" font-size="10.5" fill="{t['muted']}" opacity="0.85">{escape(credit)}</text>
  </g>
</svg>
"""


def main():
    os.makedirs(ASSETS, exist_ok=True)
    for theme in THEMES:
        with open(os.path.join(ASSETS, f"header-{theme}.svg"), "w") as f:
            f.write(header_svg(theme))
        for i, p in enumerate(PROJECTS):
            with open(os.path.join(ASSETS, f"project-{p[0]}-{theme}.svg"), "w") as f:
                f.write(project_svg(theme, p, i % 2))
    print(f"Built header and {len(PROJECTS)} project cards")


if __name__ == "__main__":
    main()
