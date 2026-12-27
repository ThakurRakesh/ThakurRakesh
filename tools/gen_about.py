"""Generates the animated About Me blocks.

Run:  python3 tools/gen_about.py   (writes assets/about/*.svg)
Each block has fixed text on the left and one moving picture on the right.
Edit BLOCKS or INDUSTRIES to change what the section says.
"""
import html
import math
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "about")
os.makedirs(OUT, exist_ok=True)
W, H, X, Y = 600, 270, 480, 135  # block size, picture centre
FONT = "'Segoe UI','Inter',-apple-system,Helvetica,Arial,sans-serif"
RED, GOLD, PINK, DARK = "#ff4d5e", "#ffc857", "#ffb8ae", "#14030a"

CSS = """
.grow{animation:grow 3s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:bottom}@keyframes grow{from{transform:scaleY(.55)}}
.spin{animation:spin 24s linear infinite;transform-box:fill-box;transform-origin:center}@keyframes spin{to{transform:rotate(360deg)}}
.pulse{animation:pulse 2.6s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes pulse{50%{transform:scale(1.25)}}
.lift{animation:lift 3.6s ease-in-out infinite}@keyframes lift{50%{transform:translateY(-10px)}}
.ring{animation:ring 3.6s ease-out infinite;transform-box:fill-box;transform-origin:center}@keyframes ring{from{transform:scale(.6);opacity:.9}to{transform:scale(1.4);opacity:0}}
.flow{stroke-dasharray:5 7;animation:flow 1.6s linear infinite}@keyframes flow{to{stroke-dashoffset:-24}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def bars():
    """Rising bars: years of experience."""
    return "".join(f'<rect class="grow" style="animation-delay:-{i * .4:.1f}s" x="{X - 76 + i * 32}" y="{Y + 70 - h}" width="22" height="{h}" rx="5" fill="{GOLD if i == 4 else RED}"/>'
                   for i, h in enumerate((44, 68, 92, 116, 144)))


def seal():
    """Turning seal with a tick: certifications."""
    pts = " ".join(f"{X + r * math.cos(math.pi * i / 16):.1f},{Y + r * math.sin(math.pi * i / 16):.1f}" for i in range(32) for r in [74 if i % 2 else 64])
    return (f'<polygon class="spin" points="{pts}" fill="{RED}"/><circle cx="{X}" cy="{Y}" r="50" fill="{DARK}"/>'
            f'<path class="pulse" d="M{X - 22} {Y + 2} l15 16 l30 -34" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')


def layers():
    """Stacked layers that float: architecture."""
    s = ""
    for i, c in enumerate(("#7a1024", "#c21f3a", RED, GOLD)):
        y = Y + 48 - i * 30
        s += f'<g class="lift" style="animation-delay:{i * .25:.2f}s"><path d="M{X} {y - 30} L{X + 78} {y} L{X} {y + 30} L{X - 78} {y} Z" fill="{c}" stroke="{DARK}" stroke-width="3"/></g>'
    return s


def shield():
    """Shield sending out rings: security."""
    rings = "".join(f'<circle class="ring" style="animation-delay:-{i * 1.2}s" cx="{X}" cy="{Y}" r="62" fill="none" stroke="{RED}" stroke-width="3"/>' for i in range(3))
    return (rings + f'<path d="M{X} {Y - 58} L{X + 48} {Y - 40} V{Y + 4} C{X + 48} {Y + 34} {X + 24} {Y + 52} {X} {Y + 62} C{X - 24} {Y + 52} {X - 48} {Y + 34} {X - 48} {Y + 4} V{Y - 40} Z" fill="{RED}"/>'
            f'<rect x="{X - 20}" y="{Y - 6}" width="40" height="32" rx="6" fill="{DARK}"/><path d="M{X - 12} {Y - 6} v-10 a12 12 0 0 1 24 0 v10" fill="none" stroke="{DARK}" stroke-width="7"/><circle class="pulse" cx="{X}" cy="{Y + 10}" r="5" fill="{GOLD}"/>')


def network():
    """Small neural network with moving signals: offline AI."""
    cols = [[(X - 74, Y + d) for d in (-46, 0, 46)], [(X, Y + d) for d in (-66, -22, 22, 66)], [(X + 74, Y + d) for d in (-28, 28)]]
    s = "".join(f'<line class="flow" x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{PINK}" stroke-opacity=".6" stroke-width="2"/>' for l, r in zip(cols, cols[1:]) for a, b in l for c, d in r)
    pts = [p for c in cols for p in c]
    return s + "".join(f'<circle class="pulse" style="animation-delay:-{i * .3:.1f}s" cx="{a}" cy="{b}" r="10" fill="{GOLD if i > 6 else RED}"/>' for i, (a, b) in enumerate(pts))


def devices():
    """Floating laptop, phone and game pad: apps and games."""
    return (f'<g class="lift"><rect x="{X - 84}" y="{Y - 62}" width="118" height="76" rx="8" fill="{DARK}" stroke="{RED}" stroke-width="5"/><path d="M{X - 98} {Y + 24} h146" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect class="grow" x="{X - 66}" y="{Y - 28}" width="16" height="28" fill="{PINK}"/><rect class="grow" style="animation-delay:-1s" x="{X - 40}" y="{Y - 42}" width="16" height="42" fill="{PINK}"/><rect class="grow" style="animation-delay:-2s" x="{X - 14}" y="{Y - 34}" width="16" height="34" fill="{PINK}"/></g>'
            f'<g class="lift" style="animation-delay:-1.2s"><rect x="{X + 40}" y="{Y - 40}" width="46" height="84" rx="9" fill="#3a0714" stroke="{GOLD}" stroke-width="5"/><circle cx="{X + 63}" cy="{Y + 32}" r="4" fill="{GOLD}"/></g>'
            f'<g class="lift" style="animation-delay:-2.2s"><rect x="{X - 62}" y="{Y + 42}" width="92" height="46" rx="23" fill="{RED}" stroke="{DARK}" stroke-width="4"/><path d="M{X - 40} {Y + 56} v18 M{X - 49} {Y + 65} h18" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/><circle cx="{X + 2}" cy="{Y + 70}" r="5" fill="{DARK}"/><circle cx="{X + 14}" cy="{Y + 60}" r="5" fill="{DARK}"/></g>')


# file, title, big text, detail lines, picture
BLOCKS = [
    ("experience", "Experience", "8+ years", ["Enterprise .NET, from database", "to front end, and leading teams"], bars),
    ("certifications", "Certified by Anthropic", "3 badges", ["Claude Certified Architect,", "Developer and Associate"], seal),
    ("architecture", "Architecture", "Built to scale", ["Clean Architecture, DDD, CQRS,", "microservices and SignalR"], layers),
    ("security", "Security", "Encrypted", ["AES-256-GCM, JWT/JWE, 2FA,", "plus ML-KEM and ML-DSA"], shield),
    ("offline-ai", "Offline AI", "Runs locally", ["Local LLMs, fine-tuning, RAG", "and scope-locked agents"], network),
    ("apps-games", "Apps and games", "21 projects", [".NET MAUI and MonoGame, with", "a game on the Microsoft Store"], devices),
]
INDUSTRIES = ["ERP", "Healthcare", "Banking", "CRM", "SaaS", "Pharma", "Retail", "Education", "Travel", "Inventory"]


def frame(w, h, label, body):
    """Wrap body in the shared crimson panel."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label, quote=True)}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14030a"/><stop offset=".55" stop-color="#3a0714"/><stop offset="1" stop-color="#6d0f22"/></linearGradient>
<clipPath id="c"><rect width="{w}" height="{h}" rx="20"/></clipPath><style>{CSS}</style></defs>
<g clip-path="url(#c)" font-family="{FONT}"><rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</g>
<rect x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="19" fill="none" stroke="#dc143c" stroke-width="3"/></svg>'''


def block(title, big, lines, picture):
    """Return one About Me block."""
    text = (f'<text x="34" y="62" font-size="22" font-weight="600" fill="#ffc9a3">{html.escape(title)}</text>'
            f'<text x="32" y="130" font-size="46" font-weight="800" fill="#fff">{html.escape(big)}</text>'
            + "".join(f'<text x="34" y="{178 + i * 30}" font-size="21" fill="#f3cfcd">{html.escape(l)}</text>' for i, l in enumerate(lines)))
    return frame(W, H, f"{title}: {big}. {' '.join(lines)}", picture() + text)


def industries():
    """Return the sliding strip of industries."""
    x, one = 0, ""
    for i, name in enumerate(INDUSTRIES):
        w = 48 + len(name) * 12.5
        one += (f'<rect x="{x:.0f}" y="24" width="{w:.0f}" height="46" rx="23" fill="{RED}" fill-opacity=".2" stroke="{GOLD if i % 3 == 1 else RED}"/>'
                f'<text x="{x + w / 2:.0f}" y="54" text-anchor="middle" font-size="21" fill="#ffe4e1">{name}</text>')
        x += w + 16
    row = f'<g transform="translate({{}} 0)">{one}</g>'
    n = 2 if x > 1200 else 4
    # the row is doubled and moved by exactly one copy, so the loop has no jump
    css = f'<style>.strip{{animation:strip 34s linear infinite}}@keyframes strip{{to{{transform:translateX(-{x:.0f}px)}}}}</style>'
    return frame(1200, 94, "Industries: " + ", ".join(INDUSTRIES), css + '<g class="strip">' + "".join(row.format(f"{x * i:.0f}") for i in range(n)) + "</g>")


for name, *rest in BLOCKS:
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(block(*rest))
with open(os.path.join(OUT, "industries.svg"), "w", encoding="utf-8") as f:
    f.write(industries())
print(f"wrote {len(BLOCKS)} blocks and the industries strip")
