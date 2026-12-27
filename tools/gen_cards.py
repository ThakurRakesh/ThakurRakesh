"""Generates the animated SVG cards used on the GitHub profile README.

Run:  python3 tools/gen_cards.py   (writes assets/projects/*.svg and assets/tech-marquee.svg)
"""
import html
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "projects")
os.makedirs(OUT, exist_ok=True)

W, H = 560, 280
CX, CY = 462, 128  # motif centre

FONT = "'Segoe UI','Inter',-apple-system,Helvetica,Arial,sans-serif"
MONO = "'Cascadia Code','JetBrains Mono',Consolas,monospace"


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- motifs
def m_neural(c1, c2):
    layers = [[-60, [-45, 0, 45]], [0, [-60, -20, 20, 60]], [60, [-30, 30]]]
    pts = [(CX + x, CY + y) for x, ys in layers for y in ys]
    edges = []
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for a in ys1:
            for b in ys2:
                edges.append((CX + x1, CY + a, CX + x2, CY + b))
    s = []
    for i, (a, b, c, d) in enumerate(edges):
        s.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{c2}" stroke-width="1.2" stroke-dasharray="4 6" opacity=".55">'
                 f'<animate attributeName="stroke-dashoffset" from="0" to="-20" dur="{1.2 + (i % 4) * .3}s" repeatCount="indefinite"/></line>')
    for i, (x, y) in enumerate(pts):
        s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{c1}" class="pulse" style="animation-delay:{i * .25:.2f}s"/>')
    return "".join(s)


def m_radar(c1, c2):
    s = [f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{c2}" stroke-opacity=".35"/>' for r in (30, 55, 80)]
    s.append(f'<line x1="{CX - 85}" y1="{CY}" x2="{CX + 85}" y2="{CY}" stroke="{c2}" stroke-opacity=".25"/>')
    s.append(f'<line x1="{CX}" y1="{CY - 85}" x2="{CX}" y2="{CY + 85}" stroke="{c2}" stroke-opacity=".25"/>')
    s.append(f'<g class="spin"><path d="M{CX} {CY} L{CX + 80} {CY} A80 80 0 0 0 {CX + 80 * math.cos(math.radians(-50)):.1f} {CY + 80 * math.sin(math.radians(-50)):.1f} Z" fill="url(#sweep)"/></g>')
    for i, (dx, dy) in enumerate([(35, -40), (-50, 20), (20, 55)]):
        s.append(f'<circle cx="{CX + dx}" cy="{CY + dy}" r="5" fill="{c1}" class="blip" style="animation-delay:{i * .9}s"/>')
    return "".join(s)


def m_orbit(c1, c2, core="🤖"):
    s = []
    for i, (r, d) in enumerate([(40, 6), (62, 9), (84, 13)]):
        s.append(f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{c2}" stroke-opacity=".3" stroke-dasharray="3 5"/>')
        s.append(f'<g><animateTransform attributeName="transform" type="rotate" from="{i * 120} {CX} {CY}" to="{i * 120 + (360 if i % 2 == 0 else -360)} {CX} {CY}" dur="{d}s" repeatCount="indefinite"/>'
                 f'<circle cx="{CX + r}" cy="{CY}" r="7" fill="{c1}"/></g>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="24" fill="{c1}" fill-opacity=".2" class="pulse"/>')
    s.append(f'<text x="{CX}" y="{CY + 9}" text-anchor="middle" font-size="26">{core}</text>')
    return "".join(s)


def m_bars(c1, c2):
    s = []
    hs = [50, 80, 62, 110, 90, 135]
    for i, h in enumerate(hs):
        x = CX - 78 + i * 28
        s.append(f'<rect x="{x}" y="{CY + 75 - h}" width="18" height="{h}" rx="4" fill="url(#g2)" class="grow" style="animation-delay:{i * .15:.2f}s"/>')
    s.append(f'<polyline points="' + " ".join(f"{CX - 69 + i * 28},{CY + 68 - h}" for i, h in enumerate(hs)) +
             f'" fill="none" stroke="{c2}" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="400" class="draw"/>')
    return "".join(s)


def m_rings(c1, c2, core="☢️"):
    s = []
    for i in range(3):
        s.append(f'<circle cx="{CX}" cy="{CY}" r="20" fill="none" stroke="{c1}" stroke-width="2" class="ripple" style="animation-delay:{i}s"/>')
    s.append(f'<text x="{CX}" y="{CY + 12}" text-anchor="middle" font-size="34">{core}</text>')
    return "".join(s)


def m_mandala(c1, c2):
    s = []
    for k, (r, n, d, dirn) in enumerate([(30, 8, 12, 1), (55, 12, 18, -1), (80, 16, 26, 1)]):
        petals = "".join(
            f'<circle cx="{CX + r * math.cos(2 * math.pi * j / n):.1f}" cy="{CY + r * math.sin(2 * math.pi * j / n):.1f}" r="{4 + k}" fill="{c1 if j % 2 else c2}" opacity=".8"/>'
            for j in range(n))
        s.append(f'<g><animateTransform attributeName="transform" type="rotate" from="0 {CX} {CY}" to="{360 * dirn} {CX} {CY}" dur="{d}s" repeatCount="indefinite"/>{petals}</g>')
    s.append(f'<text x="{CX}" y="{CY + 10}" text-anchor="middle" font-size="28">🕉️</text>')
    return "".join(s)


def m_chess(c1, c2):
    s = []
    size = 22
    ox, oy = CX - 2 * size, CY - 2 * size
    for r in range(4):
        for c in range(4):
            fill = c1 if (r + c) % 2 else "#ffe9e4"
            s.append(f'<rect x="{ox + c * size}" y="{oy + r * size}" width="{size}" height="{size}" fill="{fill}" fill-opacity="{.85 if (r + c) % 2 else .9}"/>')
    s.append(f'<rect x="{ox}" y="{oy}" width="{size * 4}" height="{size * 4}" fill="none" stroke="{c2}" stroke-width="2"/>')
    s.append(f'<text x="{ox + size * .5}" y="{oy + size * 3.75}" font-size="20" text-anchor="middle" fill="#14030a">♞'
             f'<animate attributeName="x" values="{ox + size * .5};{ox + size * 2.5};{ox + size * 1.5};{ox + size * .5}" dur="4s" repeatCount="indefinite"/>'
             f'<animate attributeName="y" values="{oy + size * 3.75};{oy + size * 2.75};{oy + size * .75};{oy + size * 3.75}" dur="4s" repeatCount="indefinite"/></text>')
    s.append(f'<text x="{CX + 62}" y="{CY - 56}" font-size="22" class="bob">🔥</text>')
    return "".join(s)


def m_particles(c1, c2, core="💀"):
    s = []
    for i in range(8):
        x = CX - 70 + i * 20
        s.append(f'<circle cx="{x}" cy="{CY + 70}" r="{3 + i % 3}" fill="{c1 if i % 2 else c2}" class="rise" style="animation-delay:{i * .35:.2f}s"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="42" fill="{c1}" fill-opacity=".18" class="pulse"/>')
    s.append(f'<text x="{CX}" y="{CY + 14}" text-anchor="middle" font-size="40" class="bob">{core}</text>')
    return "".join(s)


def m_forge(c1, c2):
    s = [f'<path d="M{CX - 60} {CY + 20} h120 l-20 25 h-80 z" fill="{c1}" fill-opacity=".8"/>',
         f'<rect x="{CX - 25}" y="{CY + 45}" width="50" height="30" fill="{c1}" fill-opacity=".6"/>']
    for i in range(10):
        ang = -150 + i * 12
        dx = 70 * math.cos(math.radians(ang))
        dy = 70 * math.sin(math.radians(ang))
        s.append(f'<circle cx="{CX}" cy="{CY + 15}" r="2.5" fill="{"#fde047" if i % 2 else c2}">'
                 f'<animate attributeName="cx" values="{CX};{CX + dx:.1f}" dur="1.1s" begin="{i * .11:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="cy" values="{CY + 15};{CY + 15 + dy:.1f}" dur="1.1s" begin="{i * .11:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="1;0" dur="1.1s" begin="{i * .11:.2f}s" repeatCount="indefinite"/></circle>')
    s.append(f'<text x="{CX + 8}" y="{CY - 5}" font-size="30" class="hammer">🔨</text>')
    return "".join(s)


def m_code(c1, c2):
    """Code-editor window whose lines type themselves in."""
    s = [f'<rect x="{CX - 80}" y="{CY - 65}" width="160" height="130" rx="10" fill="#14030a" stroke="{c1}" stroke-opacity=".8"/>']
    for i in range(3):
        s.append(f'<circle cx="{CX - 66 + i * 13}" cy="{CY - 51}" r="4" fill="{c2}" fill-opacity="{1 - i * .3:.1f}"/>')
    for i, (ind, w) in enumerate([(0, 70), (14, 95), (28, 60), (28, 82), (14, 40), (0, 24)]):
        s.append(f'<rect x="{CX - 66 + ind}" y="{CY - 34 + i * 15}" width="{w}" height="6" rx="3" fill="{c1 if i % 2 else c2}" class="type" style="animation-delay:{i * .3:.1f}s"/>')
    return "".join(s)


def m_branches(c1, c2):
    """Commit graph: a trunk and two branches with commits travelling along them."""
    paths = [f"M{CX - 80} {CY} H{CX + 80}", f"M{CX - 55} {CY} C{CX - 25} {CY} {CX - 35} {CY - 55} {CX} {CY - 55} H{CX + 65}",
             f"M{CX - 25} {CY} C{CX + 5} {CY} {CX - 5} {CY + 55} {CX + 30} {CY + 55} H{CX + 75}"]
    s = [f'<path d="{p}" fill="none" stroke="{c1}" stroke-width="3" stroke-opacity=".7"/>' for p in paths]
    for i, (dx, dy) in enumerate([(-80, 0), (-25, 0), (30, 0), (80, 0), (5, -55), (65, -55), (30, 55), (75, 55)]):
        s.append(f'<circle cx="{CX + dx}" cy="{CY + dy}" r="7" fill="#14030a" stroke="{c2}" stroke-width="3"/>')
    for i, p in enumerate(paths):
        s.append(f'<circle r="5" fill="#fff"><animateMotion dur="{2.6 + i * .5}s" repeatCount="indefinite" path="{p}"/></circle>')
    return "".join(s)


def m_form(c1, c2):
    """Document whose fields fill in one after another."""
    s = [f'<rect x="{CX - 58}" y="{CY - 78}" width="116" height="156" rx="8" fill="#fff4f2"/>',
         f'<rect x="{CX - 44}" y="{CY - 64}" width="60" height="8" rx="4" fill="{c1}"/>']
    for i in range(4):
        y = CY - 44 + i * 27
        s.append(f'<rect x="{CX - 44}" y="{y}" width="88" height="18" rx="4" fill="none" stroke="{c1}" stroke-opacity=".6"/>')
        s.append(f'<rect x="{CX - 38}" y="{y + 6}" width="{44 + (i * 17) % 32}" height="6" rx="3" fill="#7a1024" class="type" style="animation-delay:{i * .5:.1f}s"/>')
    return "".join(s)


def m_tiles(c1, c2):
    """TV screen with app tiles and a focus ring that moves between them."""
    s = [f'<rect x="{CX - 88}" y="{CY - 62}" width="176" height="110" rx="8" fill="#14030a" stroke="{c2}" stroke-width="2"/>',
         f'<rect x="{CX - 30}" y="{CY + 58}" width="60" height="5" rx="2" fill="{c2}" fill-opacity=".7"/>']
    for r in range(2):
        for c in range(3):
            s.append(f'<rect x="{CX - 74 + c * 51}" y="{CY - 46 + r * 42}" width="44" height="34" rx="6" fill="{c1}" fill-opacity="{.45 + .15 * ((r + c) % 3):.2f}"/>')
    xs = ";".join(str(CX - 76 + c * 51) for c in (0, 1, 2, 2, 1, 0, 0))
    ys = ";".join(str(CY - 48 + r * 42) for r in (0, 0, 0, 1, 1, 1, 0))
    s.append(f'<rect x="{CX - 76}" y="{CY - 48}" width="48" height="38" rx="8" fill="none" stroke="#fff" stroke-width="2.5">'
             f'<animate attributeName="x" values="{xs}" dur="7s" repeatCount="indefinite"/><animate attributeName="y" values="{ys}" dur="7s" repeatCount="indefinite"/></rect>')
    return "".join(s)


def m_tunnel(c1, c2, core):
    """Tunnel rings that rush towards the viewer around a craft."""
    s = []
    for i in range(5):
        s.append(f'<polygon points="{CX - 16},{CY - 9} {CX},{CY - 18} {CX + 16},{CY - 9} {CX + 16},{CY + 9} {CX},{CY + 18} {CX - 16},{CY + 9}" '
                 f'fill="none" stroke="{c1 if i % 2 else c2}" stroke-width="1.6" class="ripple" style="animation-delay:-{i * .6:.1f}s"/>')
    s.append(f'<text x="{CX}" y="{CY + 13}" text-anchor="middle" font-size="36" class="bob">{core}</text>')
    return "".join(s)


# ---------------------------------------------------------------- projects
# Crimson pairs: (main, highlight). Every card stays inside this family.
CRIMSON, SCARLET = ("#f0284a", "#ff8a7a"), ("#ff4438", "#ffb25e")
ROSE, EMBER = ("#ff4d73", "#ffc2cb"), ("#e8364f", "#ffc857")

# Pinned apps only. slug, emoji, title, tagline lines, chips, colours, motif, status, is_public
PROJECTS = [
    ("ai-interview-coach", "🎯", "AI Interview Coach",
     ["AI panel from dev to CEO, live", "proctoring & offline compilers"],
     ["MAUI", "Local LLMs", "SignalR"], CRIMSON, m_radar, "IN DEVELOPMENT", False),
    ("offline-agent-platform", "🤖", "Offline Agent Platform",
     ["Fully offline multi-agent platform", "with RAG over any database"],
     ["Clean Arch", "Ollama", "RAG"], SCARLET, lambda a, b: m_orbit(a, b, "🤖"), "IN DEVELOPMENT", False),
    ("llm-forge", "⚒️", "LLM Forge",
     ["Run & fine-tune local LLMs", "on Android & Windows, offline"],
     ["MAUI", "Android", "Windows"], EMBER, m_forge, "IN DEVELOPMENT", False),
    ("blackchamber-x", "🛡️", "Blackchamber-X",
     ["Air-gapped LLM studio & agents", "locked to scope & clearance"],
     [".NET 10", "MCP", "Ollama API"], ROSE, m_neural, "IN DEVELOPMENT", True),
    ("examtrail", "🚆", "ExamTrail",
     ["Govt exam prep: 20k questions per", "exam, mocks, tricks, 13 languages"],
     ["MAUI", "Android", "Offline"], SCARLET, m_bars, "IN DEVELOPMENT", False),
    ("devforge-studio", "🧑‍💻", "DevForge Studio",
     ["Developer mastery, mock interviews", "& AI exam prep, fully offline"],
     ["MAUI", "DSA", "Code visualiser"], CRIMSON, m_code, "IN DEVELOPMENT", False),
    ("masterdomains", "📚", "MasterDomains",
     ["Domain knowledge & prompt library", "across industries and platforms"],
     ["MAUI", "On-device AI", "Docker"], ROSE, m_neural, "IN DEVELOPMENT", False),
    ("polyverba", "🗣️", "Polyverba",
     ["Learn 14+ languages offline like a", "game, with an in-house AI tutor"],
     ["MAUI", "Tiny GPT", "Offline"], EMBER, lambda a, b: m_orbit(a, b, "🗣️"), "IN DEVELOPMENT", False),
    ("quantumshield-api", "🔐", "QuantumShield API",
     ["Post-quantum .NET 10 backend", "template with ML-KEM & ML-DSA"],
     [".NET 10", "PQC", "Clean Arch"], CRIMSON, lambda a, b: m_rings(a, b, "🔐"), "IN DEVELOPMENT", False),
    ("githaven", "🗄️", "GitHaven",
     ["Self-hosted private Git server for", "Windows desktop and Android"],
     ["C++", "Windows", "Android"], SCARLET, m_branches, "IN DEVELOPMENT", False),
    ("homedrive", "💾", "HomeDrive",
     ["Turns a laptop and a hard disk", "into a private home cloud"],
     ["WSL", "Docker", "Tailscale"], EMBER, lambda a, b: m_orbit(a, b, "💾"), "IN DEVELOPMENT", False),
    ("ledgerly-estates", "🏢", "Ledgerly Estates",
     ["Multi-tenant real-estate operations", "& compliance platform"],
     [".NET 10", "PostgreSQL", "PQC"], ROSE, m_bars, "IN DEVELOPMENT", False),
    ("pdf-fillable", "📄", "PDF Fillable",
     ["Turns PDFs and photos of papers", "into editable, shareable forms"],
     ["MAUI", "In-house OCR"], CRIMSON, m_form, "IN DEVELOPMENT", False),
    ("orbiq-livetv-player", "📺", "OrbiQ LiveTV Player",
     ["Live TV and world radio for phone", "and Android TV, with recording"],
     ["MAUI", "Android TV", "Windows"], SCARLET, lambda a, b: m_rings(a, b, "📺"), "IN DEVELOPMENT", False),
    ("tv-launcher", "🖥️", "TV Launcher",
     ["Custom Android TV home with live", "themes and a built-in clean-up"],
     [".NET for Android", "ADB"], EMBER, m_tiles, "IN DEVELOPMENT", True),
    ("kundali-companion-pro", "🕉️", "Kundali Companion Pro",
     ["Offline panchang, kundali,", "matching & puja vidhi"],
     ["MAUI", "Android", "Windows"], ROSE, m_mandala, "IN DEVELOPMENT", False),
    ("rook-and-roast", "♟️", "Rook & Roast",
     ["Self-learning, always-hard chess AI", "that roasts every move you make"],
     ["MAUI", "Win", "Android", "iOS"], CRIMSON, m_chess, "IN DEVELOPMENT", False),
    ("starward-reach", "🚀", "Starward Reach",
     ["3D sci-fi space strategy with", "fleets, crews & living star maps"],
     ["MonoGame", "3D", "Android"], SCARLET, lambda a, b: m_orbit(a, b, "🪐"), "IN DEVELOPMENT", False),
    ("tunnel-dart-overdrive", "🏁", "Tunnel Dart Overdrive",
     ["3D tunnel racer: beat the AI or", "race 4 players on local Wi-Fi"],
     ["3D", "Android", "Windows"], CRIMSON, lambda a, b: m_tunnel(a, b, "🚀"), "IN DEVELOPMENT", False),
    ("tunnel-dart-iron-ambush", "💥", "Tunnel Dart: Iron Ambush",
     ["Tunnel combat with AI enemies,", "level bosses & offline LAN co-op"],
     [".NET MAUI", "Android", "Windows"], ROSE, lambda a, b: m_tunnel(a, b, "🚁"), "IN DEVELOPMENT", False),
    ("skyfire-zerodrop", "🪂", "SkyFire-ZeroDrop",
     ["Battle-royale game with its own", ".NET match server"],
     [".NET 10", "MAUI", "SQLite"], EMBER, lambda a, b: m_particles(a, b, "🪂"), "EARLY ALPHA", False),
]


def card(slug, emoji, title, lines, chips, colours, motif, status, is_public):
    c1, c2 = colours
    pill_col = c2
    repo = "PUBLIC REPO" if is_public else "PRIVATE REPO"
    pill_w = 30 + len(status) * 7.6
    chip_svg, x = [], 28
    for ch in chips:
        w = 16 + len(ch) * 7
        chip_svg.append(f'<rect x="{x}" y="226" width="{w}" height="24" rx="12" fill="{c1}" fill-opacity=".18" stroke="{c1}" stroke-opacity=".6"/>'
                        f'<text x="{x + w / 2}" y="242" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="#ffe4e1">{esc(ch)}</text>')
        x += w + 8
    tagline = "".join(f'<text x="28" y="{150 + i * 22}" font-family="{FONT}" font-size="14.5" fill="#f3cfcd">{esc(l)}</text>' for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)} — {esc(' '.join(lines))}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14030a"/><stop offset=".55" stop-color="#3a0714"/><stop offset="1" stop-color="#6d0f22"/></linearGradient>
  <linearGradient id="g2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <linearGradient id="bd" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{c1}"><animate attributeName="stop-color" values="{c1};{c2};{c1}" dur="6s" repeatCount="indefinite"/></stop>
    <stop offset="1" stop-color="{c2}"><animate attributeName="stop-color" values="{c2};{c1};{c2}" dur="6s" repeatCount="indefinite"/></stop>
  </linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="{c1}" stop-opacity=".45"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>
  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c2}" stop-opacity="0"/><stop offset="1" stop-color="{c2}" stop-opacity=".55"/></linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <style>
    .in   {{ animation: in .9s ease-out backwards; }}
    @keyframes in {{ from {{ transform: translateY(10px); }} }}
    .pulse {{ animation: pulse 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes pulse {{ 0%,100% {{ opacity:.55; transform: scale(.9); }} 50% {{ opacity:1; transform: scale(1.12); }} }}
    .spin {{ animation: spin 3s linear infinite; transform-origin: {CX}px {CY}px; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    .blip {{ animation: blip 2.7s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes blip {{ 0% {{ opacity:0; transform: scale(.4); }} 15% {{ opacity:1; transform: scale(1.4); }} 100% {{ opacity:0; }} }}
    .ripple {{ animation: ripple 3s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes ripple {{ from {{ transform: scale(1); opacity:.9; }} to {{ transform: scale(4.2); opacity:0; }} }}
    .grow {{ animation: grow 2.8s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: bottom; }}
    @keyframes grow {{ from {{ transform: scaleY(.35); }} to {{ transform: scaleY(1); }} }}
    .draw {{ animation: draw 4s ease-in-out infinite; }}
    @keyframes draw {{ 0% {{ stroke-dashoffset: 600; }} 60%,100% {{ stroke-dashoffset: 0; }} }}
    .fan {{ animation: fan 3.2s ease-in-out infinite alternate; transform-origin: {CX}px {CY + 70}px; }}
    @keyframes fan {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(var(--a)); }} }}
    .bob {{ animation: bob 2.2s ease-in-out infinite; }}
    @keyframes bob {{ 50% {{ transform: translateY(-6px); }} }}
    .float {{ animation: float 3.6s ease-in-out infinite; }}
    @keyframes float {{ 50% {{ transform: translateY(-10px); opacity:.7; }} }}
    .speed {{ animation: speed .9s linear infinite; }}
    @keyframes speed {{ from {{ transform: translateY(-30px); opacity:0; }} 50% {{ opacity:1; }} to {{ transform: translateY(40px); opacity:0; }} }}
    .rise {{ animation: rise 2.8s ease-in infinite; }}
    @keyframes rise {{ from {{ transform: translateY(0); opacity:0; }} 20% {{ opacity:1; }} to {{ transform: translateY(-140px); opacity:0; }} }}
    .hammer {{ animation: hammer 1.1s ease-in-out infinite; transform-box: fill-box; transform-origin: 80% 80%; }}
    @keyframes hammer {{ 0%,100% {{ transform: rotate(0); }} 40% {{ transform: rotate(-35deg); }} }}
    .dust {{ animation: dust 2.6s ease-in infinite; }}
    @keyframes dust {{ 0%,30% {{ transform: translate(0,0); opacity:1; }} 100% {{ transform: translate(-60px,-50px) rotate(90deg); opacity:0; }} }}
    .brush {{ animation: brush 1.3s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: top; }}
    @keyframes brush {{ from {{ transform: rotate(18deg); }} to {{ transform: rotate(-18deg); }} }}
    .type {{ animation: type 3.5s ease-out infinite; transform-box: fill-box; transform-origin: left; }}
    @keyframes type {{ 0% {{ transform: scaleX(0); }} 25%,100% {{ transform: scaleX(1); }} }}
    .scan {{ animation: scan 5s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-80px); }} to {{ transform: translateY({H}px); }} }}
    .live {{ animation: blink 1.4s ease-in-out infinite; }}
    @keyframes blink {{ 50% {{ opacity:.25; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
  </style>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <circle cx="{CX}" cy="{CY}" r="150" fill="url(#glow)"/>
  <path d="M0 {H} L0 214 L70 176 L128 208 L205 160 L290 216 L372 178 L450 222 L{W} 170 L{W} {H} Z" fill="#14030a" fill-opacity=".45"/>
  <g>{motif(c1, c2)}</g>
  <rect class="scan" x="0" y="0" width="{W}" height="80" fill="url(#scan)"/>
  <g class="in">
    <rect x="28" y="28" width="{pill_w:.0f}" height="22" rx="11" fill="{pill_col}" fill-opacity=".18" stroke="{pill_col}" stroke-opacity=".7"/>
    <circle cx="40" cy="39" r="4" fill="{pill_col}" class="live"/>
    <text x="50" y="43" font-family="{MONO}" font-size="11" font-weight="700" fill="{pill_col}" letter-spacing=".5">{esc(status)}</text>
  </g>
  <g class="in" style="animation-delay:.2s">
    <text x="28" y="105" font-family="{FONT}" font-size="24" font-weight="800" fill="#fff">{emoji} {esc(title)}</text>
  </g>
  <g class="in" style="animation-delay:.4s">{tagline}</g>
  <g class="in" style="animation-delay:.6s">{"".join(chip_svg)}</g>
  <text x="{W - 28}" y="242" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing=".5" fill="#f3cfcd">{repo}</text>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#bd)" stroke-width="2"/>
</svg>'''


for old in os.listdir(OUT):  # cards of apps that are no longer pinned
    if old[:-4] not in {p[0] for p in PROJECTS}:
        os.remove(os.path.join(OUT, old))

for p in PROJECTS:
    with open(os.path.join(OUT, p[0] + ".svg"), "w", encoding="utf-8") as f:
        f.write(card(*p))


# ---------------------------------------------------------------- tech marquee
TECH = ["C#", ".NET 10", "ASP.NET Core", "Web API", "Blazor", ".NET MAUI", "EF Core", "LINQ", "SignalR", "gRPC", "OData",
        "SQL Server", "PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite", "Azure", "Key Vault", "Blob Storage", "App Service",
        "Docker", "Kubernetes", "CI/CD", "GitHub Actions", "React", "Angular", "TypeScript", "MudBlazor", "DevExpress",
        "MonoGame", "Stride", "Ollama", "Local LLMs", "RAG", "LoRA / QLoRA", "Hugging Face", "Python", "AI Agents",
        "AES-256-GCM", "ML-KEM / ML-DSA", "JWT / JWE", "2FA / OTP", "Microsoft Graph", "CQRS", "DDD", "Microservices", "MSTest", "TDD"]
cols = ["#f0284a", "#ff8a7a", "#ff4438", "#ffb25e", "#ff4d73", "#ffc857"]


def row(items, y, dur, reverse=False):
    x, parts = 0, []
    for i, t in enumerate(items):
        w = 26 + len(t) * 8.2
        c = cols[i % len(cols)]
        parts.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".55"/>'
                     f'<text x="{x + w / 2:.0f}" y="{y + 22}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#ffe4e1">{esc(t)}</text>')
        x += w + 12
    total = x
    body = "".join(parts)
    frm, to = (f"-{total:.0f}", "0") if reverse else ("0", f"-{total:.0f}")
    return (f'<g><animateTransform attributeName="transform" type="translate" from="{frm} 0" to="{to} 0" dur="{dur}s" repeatCount="indefinite"/>'
            f'{body}<g transform="translate({total:.0f} 0)">{body}</g></g>')


half = len(TECH) // 2
marquee = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="110" viewBox="0 0 1200 110" role="img" aria-label="Tech stack: {esc(', '.join(TECH))}">
<defs>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".06" stop-color="#fff" stop-opacity="1"/>
    <stop offset=".94" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="m"><rect width="1200" height="110" fill="url(#fade)"/></mask>
  <clipPath id="c"><rect width="1200" height="110" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="1200" height="110" fill="#22050d"/>
  <g mask="url(#m)">
    {row(TECH[:half], 12, 60)}
    {row(TECH[half:], 62, 70, reverse=True)}
  </g>
</g>
</svg>'''
with open(os.path.join(ROOT, "assets", "tech-marquee.svg"), "w", encoding="utf-8") as f:
    f.write(marquee)

print(f"wrote {len(PROJECTS)} cards + tech marquee")
