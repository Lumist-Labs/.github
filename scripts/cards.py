"""Writes profile/assets/cards/<name>-{light,dark}.svg for the org profile. Run: python3 scripts/cards.py

Copy is lumist-website's src/data/home.ts and products.ts, condensed; nothing here should claim more than the site does.
"""
import base64
import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

from theme import MONO, SANS, THEMES

SERIF = "'Source Serif 4', 'Iowan Old Style', Georgia, serif"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "profile" / "assets"

PRODUCTS = [
    ("vector", "Vector", "#7c5cff", "01", "DISCOVER", ["Find where AI creates value,", "and what it takes."]),
    ("lumilearn", "LumiLearn", "#1b8fd0", "02", "EMPOWER", ["Build the skills that", "make AI stick."]),
    ("lumios", "LumiOS", "#6957d8", "03", "BUILD", ["Turn what works into", "company capability."]),
]
PHASES = [
    ("Discover", ["Where the company stands", "with AI, vs. where it thinks."], "A shortlist worth funding"),
    ("Empower", ["Strategy, governance, change", "and skills for each role."], "Ready to run what gets built"),
    ("Build", ["Agents and systems wired", "into real data and workflows."], "ROI you can measure"),
]
AUDIENCES = [
    ("Company Leaders", ["CEOs, COOs, CFOs and functional", "leaders at mid-market and", "small-enterprise companies."]),
    ("Sponsors", ["PE general partners and deal", "teams choosing where to", "fund next."]),
    ("Operating Partners", ["PE operating partners", "coordinating the", "transformation playbook."]),
]
PATH = [
    ("WEEK 1", "Kickoff", ["One hour with leadership.", "Document analysis begins."]),
    ("WEEKS 1–3", "Diagnostic", ["AI-readiness diagnostic,", "45–60 min per person."]),
    ("WEEKS 3–4", "Interviews", ["Targeted operator interviews.", "CEO readout, end of month one."]),
    ("MONTHS 2–3", "Empower & Build", ["Working systems, and people", "trained to run them."]),
]
WHY = [
    ("A diagnosis comes first.", "Evidence before anyone commits to a build."),
    ("Run by operators.", "People who have run P&Ls and built graduate curricula."),
    ("Systems your team can run.", "We build inside the business and hand off ownership."),
    ("A partner beyond the launch.", "Support keeps systems, workflows and people current."),
]
TEAM = [
    ("spencer-lyon", "Spencer Lyon", "FOUNDER"),
    ("sarah-oyungu", "Sarah Oyungu", "AI ADOPTION LEAD"),
    ("justino-molinaro", "Justino Molinaro", "AI ENABLEMENT LEAD"),
    ("dominick-giordano", "Dominick Giordano", "SENIOR SOFTWARE ENGINEER"),
    ("garett-wilson", "Garett Wilson", "BACKEND SOFTWARE ENGINEER"),
]

MARK = """<rect x="8" y="8" width="496" height="496" rx="104" fill="#5943C0"/>
  <g transform="translate(84 35) scale(1.72)">
    <path d="M45 10 L14 46 C10 51 8 57 8 64 L8 224 C8 234 14 242 24 242 L175 242 L147 222 C136 214 124 210 112 210 C80 210 50 215 14 227 C32 208 45 184 45 158 Z" fill="#FFFFFF"/>
    {rays}
  </g>"""
RAYS = [
    ("M14 227 Q77 142 145 83 Q106 162 14 227 Z", "#FFFFFF"),
    ("M14 227 Q97 173 166 133 Q110 188 14 227 Z", "#D8D0FF"),
    ("M14 227 Q96 190 178 168 Q106 208 14 227 Z", "#AFA3FF"),
]


def data_uri(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


def lines(x, y, rows, size, gap, fill, family=SANS, anchor="start", extra=""):
    spans = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else gap}">{escape(r)}</tspan>' for i, r in enumerate(rows))
    return f'<text y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{spans}</text>'


def keys_on(i, n, edge=0.03):
    """keyTimes/values that hold step i of n lit for its slice of the loop."""
    a, b = i / n, (i + 1) / n
    ks = sorted({0, a, min(a + edge, b), max(b - edge, a), b, 1})
    vals = ["1" if a + edge <= k <= b - edge else "0" for k in ks]
    return ";".join(f"{k:.3f}" for k in ks), vals


def frame(w, h, t, body, bg=None, glow=0.3):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <clipPath id="card"><rect width="{w}" height="{h}" rx="20"/></clipPath>
    <radialGradient id="light" cx="0.5" cy="0" r="0.8">
      <stop offset="0" stop-color="{t["glow"]}" stop-opacity="{glow}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#card)">
    <rect width="{w}" height="{h}" fill="{bg or t["bg"]}"/>
    <rect width="{w}" height="{h}" fill="url(#light)"/>
    {body}
  </g>
</svg>
"""


def eyebrow(x, y, text, t, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{MONO}" font-size="14" letter-spacing="3.5" fill="{t["accent"]}">{escape(text)}</text>'


def title(x, y, text, t, size=38, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SERIF}" font-size="{size}" letter-spacing="-0.6" fill="{t["ink"]}">{escape(text)}</text>'


def hero(t):
    w, h = 1200, 320
    hx, hy, size = 930, 172, 84
    rng = random.Random(7)
    stars = "".join(
        f'<circle cx="{rng.uniform(620, 1190):.0f}" cy="{rng.uniform(10, 310):.0f}" r="{rng.choice([0.8, 1, 1.3, 1.6])}" fill="{t["accent"]}" opacity="0.15">'
        f'<animate attributeName="opacity" values="0.1;0.6;0.1" dur="{rng.uniform(2.5, 6):.1f}s" begin="{rng.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(50)
    )
    spokes, pulses, badges, apps = [], [], [], []
    for i, ((slug, name, colour, num, phase, _), angle) in enumerate(zip(PRODUCTS, (270, 150, 30))):
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        ix, iy = hx + ca * 120, hy + sa * 60
        ox, oy = hx + ca * 215, hy + sa * 104
        spokes.append(f'<line x1="{hx}" y1="{hy}" x2="{ox:.0f}" y2="{oy:.0f}" stroke="{t["accent"]}" stroke-width="1.3" stroke-dasharray="3 5" opacity="0.5"/>')
        # One signal per phase, in order: hub -> phase -> product, so the loop reads Discover, Empower, Build.
        kt, vals = keys_on(i, 3, 0.02)
        pulses.append(
            f'<circle r="4" fill="{colour}" opacity="0"><animateMotion path="M{hx} {hy} L{ox:.0f} {oy:.0f}" keyPoints="0;0;1;1" keyTimes="0;{i / 3:.3f};{(i + 0.8) / 3:.3f};1" calcMode="linear" dur="7.5s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{";".join(vals)}" keyTimes="{kt}" dur="7.5s" repeatCount="indefinite"/></circle>'
        )
        bw = 128
        badges.append(
            f'<g><rect x="{ix - bw / 2:.0f}" y="{iy - 14:.0f}" width="{bw}" height="28" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>'
            f'<rect x="{ix - bw / 2:.0f}" y="{iy - 14:.0f}" width="{bw}" height="28" rx="14" fill="none" stroke="{colour}" stroke-width="2" opacity="0">'
            f'<animate attributeName="opacity" values="{";".join(vals)}" keyTimes="{kt}" dur="7.5s" repeatCount="indefinite"/></rect>'
            f'<text x="{ix:.0f}" y="{iy + 4.5:.0f}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{t["accent"]}">{num} {phase}</text></g>'
        )
        label_y = oy - 30 if angle == 270 else oy + 38
        apps.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="0 2;0 -3;0 2" dur="4s" begin="{-i * 1.3:.1f}s" repeatCount="indefinite"/>'
            f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="26" fill="{colour}" opacity="0.25"><animate attributeName="r" values="22;30;22" dur="3s" begin="{-i:.0f}s" repeatCount="indefinite"/></circle>'
            f'<clipPath id="ic{i}"><rect x="{ox - 18:.0f}" y="{oy - 18:.0f}" width="36" height="36" rx="9"/></clipPath>'
            f'<image href="{data_uri(ASSETS / "apps" / f"{slug}.png")}" x="{ox - 18:.0f}" y="{oy - 18:.0f}" width="36" height="36" clip-path="url(#ic{i})"/>'
            f'<text x="{ox:.0f}" y="{label_y:.0f}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="{t["ink"]}">{name}</text></g>'
        )
    rays = "".join(
        f'<path d="{d}" fill="{fill}" transform-origin="14 227"><animateTransform attributeName="transform" type="scale" values="0;0;1;1;0" '
        f'keyTimes="0;{0.08 + i * 0.08:.2f};{0.16 + i * 0.08:.2f};0.9;1" dur="6s" repeatCount="indefinite"/></path>'
        for i, (d, fill) in enumerate(RAYS)
    )
    body = f"""<defs>
      <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#2866f6"/><stop offset="0.5" stop-color="#6957d8"/><stop offset="1" stop-color="#6ebcf0"/>
        <animateTransform attributeName="gradientTransform" type="translate" values="-0.5 0;0.5 0;-0.5 0" dur="10s" repeatCount="indefinite"/>
      </linearGradient>
      <radialGradient id="halo"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="0.7"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>
    </defs>
    {stars}
    {"".join(spokes)}
    {"".join(pulses)}
    <circle cx="{hx}" cy="{hy}" r="70" fill="url(#halo)"><animate attributeName="r" values="58;80;58" dur="6s" repeatCount="indefinite"/></circle>
    <g transform="translate({hx - size / 2} {hy - size / 2}) scale({size / 512})">{MARK.format(rays=rays)}</g>
    {"".join(badges)}
    {"".join(apps)}
    {eyebrow(64, 70, "LUMIST LABS · APPLIED AI", t, "start")}
    <text font-family="{SERIF}" font-size="56" letter-spacing="-1.6" fill="{t["ink"]}"><tspan x="62" y="136">Applied AI starts</tspan><tspan x="62" y="196">with your people.</tspan></text>
    <rect x="64" y="218" width="300" height="5" rx="2.5" fill="url(#sweep)"/>
    {lines(64, 258, ["Strategy, governance, custom software and", "hands-on training for mid-market companies."], 19, 27, t["muted"])}"""
    return frame(w, h, t, body)


def bet(t):
    w, h = 1040, 260
    body = f"""{eyebrow(w / 2, 46, "OUR BET IS SIMPLE", t)}
    {title(w / 2, 104, "Software and the models behind it depreciate over time.", t, 32)}
    <text x="{w / 2}" y="158" text-anchor="middle" font-family="{SERIF}" font-size="40" font-style="italic" letter-spacing="-0.8" fill="{t["accent"]}">Your people are the durable asset.</text>
    <rect x="{w / 2 - 300}" y="174" width="600" height="4" rx="2" fill="{t["glow"]}" transform-origin="{w / 2} 176">
      <animateTransform attributeName="transform" type="scale" values="0 1;1 1;1 1;0 1" keyTimes="0;0.25;0.85;1" dur="7s" repeatCount="indefinite"
        calcMode="spline" keySplines="0.16 1 0.3 1;0 0 1 1;0.7 0 0.84 0"/>
    </rect>
    {lines(w / 2, 214, ["Give them the right technology and they do more of what only people can do:", "see the connections, build the relationships, find the answer no one else saw."], 16, 22, t["muted"], anchor="middle")}"""
    return frame(w, h, t, body)


def phases(t):
    w, h = 1200, 360
    cw, ch, gap = 330, 236, 60
    x0, y0, cycle = (w - 3 * cw - 2 * gap) / 2, 86, 9
    out = [eyebrow(w / 2, 48, "THE THREE PHASES", t)]
    for i, (name, rows, outcome) in enumerate(PHASES):
        x = x0 + i * (cw + gap)
        kt, vals = keys_on(i, 3, 0.04)
        out.append(f"""<rect x="{x - 6}" y="{y0 - 6}" width="{cw + 12}" height="{ch + 12}" rx="24" fill="{t["glow"]}" opacity="0">
      <animate attributeName="opacity" values="{";".join(v.replace("1", "0.45") for v in vals)}" keyTimes="{kt}" dur="{cycle}s" repeatCount="indefinite"/></rect>
    <rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="20" fill="{t["tile"]}" stroke="{t["line"]}"/>
    <rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="20" fill="none" stroke="{t["accent"]}" stroke-width="2" opacity="0">
      <animate attributeName="opacity" values="{";".join(vals)}" keyTimes="{kt}" dur="{cycle}s" repeatCount="indefinite"/></rect>
    <text x="{x + 28}" y="{y0 + 40}" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t["accent"]}">PHASE 0{i + 1}</text>
    <text x="{x + 26}" y="{y0 + 92}" font-family="{SERIF}" font-size="46" letter-spacing="-1" fill="{t["ink"]}">{name}</text>
    {lines(x + 28, y0 + 128, rows, 18, 25, t["muted"])}
    <line x1="{x + 28}" y1="{y0 + 176}" x2="{x + cw - 28}" y2="{y0 + 176}" stroke="{t["line"]}"/>
    <text x="{x + 28}" y="{y0 + 210}" font-family="{SANS}" font-size="16" font-weight="700" fill="{t["ink"]}">→ {escape(outcome)}</text>""")
        if i < 2:
            x1, x2, y = x + cw + 8, x + cw + gap - 8, y0 + ch / 2
            s = (i + 1) / 3 - 0.08
            out.append(f"""<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{t["line"]}" stroke-width="2" stroke-dasharray="3 5"/>
    <circle r="5" cx="{x1}" cy="{y}" fill="{t["accent"]}" opacity="0">
      <animate attributeName="cx" values="{x1};{x1};{x2};{x2}" keyTimes="0;{s:.3f};{s + 0.1:.3f};1" dur="{cycle}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{s:.3f};{s + 0.01:.3f};{s + 0.09:.3f};{s + 0.1:.3f};1" dur="{cycle}s" repeatCount="indefinite"/></circle>""")
    return frame(w, h, t, "\n    ".join(out))


def header(eye, text, t):
    w, h = 1040, 112
    body = f"""{eyebrow(w / 2, 38, eye, t)}
    {title(w / 2, 84, text, t, 38)}"""
    return frame(w, h, t, body, glow=0.35)


def product(i, slug, name, colour, num, phase, rows, t):
    w, h = 340, 220
    off = f"{-i * 1.3:.1f}s"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <clipPath id="card"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18"/></clipPath>
    <clipPath id="icon"><rect x="28" y="30" width="60" height="60" rx="14"/></clipPath>
    <radialGradient id="glow" cx="0.2" cy="0.25" r="0.7">
      <stop offset="0" stop-color="{colour}" stop-opacity="0.32"/><stop offset="1" stop-color="{colour}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#card)">
    <rect width="{w}" height="{h}" fill="{t["tile"]}"/>
    <rect width="{w}" height="{h}" fill="url(#glow)"><animate attributeName="opacity" values="0.55;1;0.55" dur="6s" begin="{off}" repeatCount="indefinite"/></rect>
    <rect x="-120" y="0" width="90" height="{h}" fill="url(#sheen)" transform="skewX(-18)">
      <animate attributeName="x" values="-120;-120;{w + 80}" keyTimes="0;0.75;1" dur="8s" begin="{off}" repeatCount="indefinite"/>
    </rect>
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 2;0 -3;0 2" dur="4s" begin="{off}" repeatCount="indefinite"
        calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      <rect x="26" y="28" width="64" height="64" rx="16" fill="{colour}" opacity="0.25"/>
      <image href="{data_uri(ASSETS / "apps" / f"{slug}.png")}" x="28" y="30" width="60" height="60" clip-path="url(#icon)" preserveAspectRatio="xMidYMid slice"/>
    </g>
    <text x="106" y="56" font-family="{SERIF}" font-size="30" letter-spacing="-0.6" fill="{t["ink"]}">{name}</text>
    <text x="107" y="82" font-family="{MONO}" font-size="12" letter-spacing="1.8" fill="{colour}">PHASE {num} · {phase}</text>
    {lines(28, 136, rows, 17, 24, t["muted"])}
    <text x="28" y="{h - 22}" font-family="{SANS}" font-size="14" font-weight="700" fill="{t["accent"]}">lumistlabs.ai/products/{slug} →</text>
    <rect x="0" y="{h - 4}" width="{w}" height="4" fill="{colour}" opacity="0.75"/>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="none" stroke="{t["line"]}"/>
</svg>
"""


def audiences(t):
    w, h = 1040, 290
    cw, gap = 312, 20
    x0 = (w - 3 * cw - 2 * gap) / 2
    out = [eyebrow(w / 2, 44, "WHO WE WORK WITH", t), title(w / 2, 90, "Leaders, and the investors who back them.", t, 32)]
    for i, (name, rows) in enumerate(AUDIENCES):
        x, y = x0 + i * (cw + gap), 116
        kt, vals = keys_on(i, 3, 0.04)
        out.append(f"""<rect x="{x}" y="{y}" width="{cw}" height="148" rx="16" fill="{t["tile"]}" stroke="{t["line"]}"/>
    <rect x="{x}" y="{y}" width="{cw}" height="148" rx="16" fill="none" stroke="{t["accent"]}" stroke-width="2" opacity="0">
      <animate attributeName="opacity" values="{";".join(vals)}" keyTimes="{kt}" dur="9s" repeatCount="indefinite"/></rect>
    <text x="{x + 24}" y="{y + 32}" font-family="{MONO}" font-size="12" letter-spacing="2.5" fill="{t["accent"]}">AUDIENCE 0{i + 1}</text>
    <text x="{x + 23}" y="{y + 64}" font-family="{SERIF}" font-size="26" letter-spacing="-0.4" fill="{t["ink"]}">{name}</text>
    {lines(x + 24, y + 92, rows, 15, 20, t["muted"])}""")
    return frame(w, h, t, "\n    ".join(out))


def path(t):
    w, h, cycle = 1040, 300, 10
    n = len(PATH)
    col = w / n
    ly = 134
    xs = [col * i + col / 2 for i in range(n)]
    out = [
        eyebrow(w / 2, 44, "THE FIRST 90 DAYS", t),
        title(w / 2, 90, "From kickoff to capability handoff.", t, 32),
        f'<line x1="{xs[0]}" y1="{ly}" x2="{xs[-1]}" y2="{ly}" stroke="{t["line"]}" stroke-width="3" stroke-linecap="round"/>',
        f'<line x1="{xs[0]}" y1="{ly}" x2="{xs[0]}" y2="{ly}" stroke="{t["accent"]}" stroke-width="3" stroke-linecap="round">'
        f'<animate attributeName="x2" values="{xs[0]};{xs[-1]};{xs[-1]};{xs[0]}" keyTimes="0;0.7;0.92;1" dur="{cycle}s" repeatCount="indefinite"/></line>',
    ]
    for i, (when, name, rows) in enumerate(PATH):
        x = xs[i]
        # The bar reaches stop i at 0.7 * i/(n-1) of the loop; light it then and keep it lit until the reset.
        at = 0.7 * i / (n - 1)
        kt = f"0;{max(at - 0.001, 0):.3f};{at + 0.02:.3f};0.92;0.97;1"
        out.append(f"""<circle cx="{x}" cy="{ly}" r="11" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="3"/>
    <circle cx="{x}" cy="{ly}" r="11" fill="{t["accent"]}" opacity="{1 if i == 0 else 0}">
      <animate attributeName="opacity" values="{"1;1" if i == 0 else "0;0"};1;1;0;{1 if i == 0 else 0}" keyTimes="{kt}" dur="{cycle}s" repeatCount="indefinite"/></circle>
    <circle cx="{x}" cy="{ly}" r="11" fill="none" stroke="{t["accent"]}" stroke-width="2" opacity="0">
      <animate attributeName="r" values="11;11;26;26" keyTimes="0;{at:.3f};{at + 0.08:.3f};1" dur="{cycle}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0;0.8;0;0" keyTimes="0;{at:.3f};{at + 0.005:.3f};{at + 0.08:.3f};1" dur="{cycle}s" repeatCount="indefinite"/></circle>
    <text x="{x}" y="{ly + 46}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{t["accent"]}">{when}</text>
    <text x="{x}" y="{ly + 78}" text-anchor="middle" font-family="{SERIF}" font-size="24" letter-spacing="-0.4" fill="{t["ink"]}">{escape(name)}</text>
    {lines(x, ly + 106, rows, 14.5, 20, t["muted"], anchor="middle")}""")
    return frame(w, h, t, "\n    ".join(out))


def why(t):
    w, h = 1040, 280
    cw, chh, gap = 488, 86, 16
    x0 = (w - 2 * cw - gap) / 2
    out = [eyebrow(w / 2, 44, "WHY IT WORKS", t)]
    for i, (head, text) in enumerate(WHY):
        x, y = x0 + (i % 2) * (cw + gap), 72 + (i // 2) * (chh + gap)
        kt, vals = keys_on(i, 4, 0.03)
        out.append(f"""<rect x="{x}" y="{y}" width="{cw}" height="{chh}" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>
    <rect x="{x}" y="{y}" width="4" height="{chh}" rx="2" fill="{t["accent"]}" opacity="0.25">
      <animate attributeName="opacity" values="{";".join("1" if v == "1" else "0.25" for v in vals)}" keyTimes="{kt}" dur="10s" repeatCount="indefinite"/></rect>
    <text x="{x + 26}" y="{y + 36}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t["accent"]}">0{i + 1}</text>
    <text x="{x + 62}" y="{y + 37}" font-family="{SERIF}" font-size="23" letter-spacing="-0.3" fill="{t["ink"]}">{escape(head)}</text>
    <text x="{x + 62}" y="{y + 64}" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{escape(text)}</text>""")
    return frame(w, h, t, "\n    ".join(out))


def team(t):
    w, h = 1040, 344
    col = w / len(TEAM)
    r, cy = 54, 176
    out = [eyebrow(w / 2, 44, "THE TEAM", t), title(w / 2, 86, "Operators, educators and engineers.", t, 30)]
    for i, (slug, name, role) in enumerate(TEAM):
        cx = col * i + col / 2
        out.append(f"""<g><animateTransform attributeName="transform" type="translate" values="0 2;0 -3;0 2" dur="4.5s" begin="{-i * 0.9:.1f}s" repeatCount="indefinite"
        calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
    <circle cx="{cx}" cy="{cy}" r="{r + 9}" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-dasharray="6 9" opacity="0.7">
      <animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};{360 if i % 2 else -360} {cx} {cy}" dur="24s" repeatCount="indefinite"/></circle>
    <clipPath id="p{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="{t["tile"]}"/>
    <image href="{data_uri(ASSETS / "team" / f"{slug}.png")}" x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" clip-path="url(#p{i})" preserveAspectRatio="xMidYMin slice"/></g>
    <text x="{cx}" y="{cy + r + 44}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["ink"]}">{name}</text>
    <text x="{cx}" y="{cy + r + 68}" text-anchor="middle" font-family="{MONO}" font-size="10.5" letter-spacing="0.8" fill="{t["accent"]}">{role}</text>""")
    return frame(w, h, t, "\n    ".join(out))


def closer(t):
    w, h = 1040, 210
    # Same ink band in both themes, like the site's closing section; the dark theme lifts it to iris so it still reads as a band.
    bg = "#111418" if t["bg"] == THEMES["light"]["bg"] else "#2a2266"
    bx, by, bw, bh = w / 2 - 92, 134, 184, 46
    body = f"""<text x="{w / 2}" y="54" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="3.5" fill="#afa3ff">GET STARTED</text>
    <text x="{w / 2}" y="106" text-anchor="middle" font-family="{SERIF}" font-size="40" letter-spacing="-0.8" fill="#f3efe6">See where AI fits in your business.</text>
    <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="23" fill="none" stroke="#afa3ff" stroke-width="2" transform-origin="{w / 2} {by + bh / 2}">
      <animateTransform attributeName="transform" type="scale" values="1;1.18 1.5" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.8;0" dur="2.4s" repeatCount="indefinite"/></rect>
    <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="23" fill="#6957d8"/>
    <text x="{w / 2}" y="{by + 30}" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="#ffffff">Talk to us →</text>"""
    return frame(w, h, dict(t, glow="#5943c0"), body, bg=bg, glow=0.5)


out = ASSETS / "cards"
out.mkdir(exist_ok=True)
for theme, t in THEMES.items():
    for name, svg in [
        ("hero", hero(t)), ("bet", bet(t)), ("phases", phases(t)), ("audiences", audiences(t)),
        ("path", path(t)), ("why", why(t)), ("team", team(t)), ("closer", closer(t)),
        ("products-header", header("THREE PRODUCTS", "Each useful on its own.", t)),
    ]:
        (out / f"{name}-{theme}.svg").write_text(svg)
    for i, p in enumerate(PRODUCTS):
        (out / f"{p[0]}-{theme}.svg").write_text(product(i, *p, t))
