"""Generates the crimson banner, divider and footer for the profile README.

Run:  python3 tools/gen_banner.py   (writes assets/banner.svg, assets/divider.svg, assets/footer.svg)
"""
import os
import random

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
W, H = 1200, 400
FONT = "'Segoe UI','Inter',-apple-system,Helvetica,Arial,sans-serif"
MONO = "'Cascadia Code','JetBrains Mono',Consolas,monospace"
STILL = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def ridge(rng, base, amp, step):
    """Return one jagged mountain ridge as a closed path. base = mean height, amp = peak size."""
    pts, x, up = [], -step, True
    while x < W + step:
        pts.append((x, base - (amp if up else -amp * .35) * rng.uniform(.45, 1)))
        x += step * rng.uniform(.6, 1.2)
        up = not up
    return f"M-20 {H} L" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f" L{W + 20} {H} Z"


def embers(rng, n):
    """Return n sparks that rise and fade. Purpose: slow life in the background."""
    out = []
    for _ in range(n):
        x, r, d = rng.randint(10, W - 10), rng.uniform(1, 2.8), rng.uniform(6, 13)
        out.append(f'<circle class="ember" cx="{x}" cy="{rng.randint(300, 400)}" r="{r:.1f}" fill="{rng.choice(["#ffb25e", "#ff6b57", "#ffd9a0"])}" '
                   f'style="animation-duration:{d:.1f}s;animation-delay:-{rng.uniform(0, d):.1f}s"/>')
    return "".join(out)


def banner():
    """Return the banner: crimson sun behind mountain ridges, embers, name and role."""
    rng = random.Random(11)
    ridges = "".join(f'<path d="{ridge(rng, b, a, s)}" fill="{c}"/>' for b, a, s, c in
                     [(300, 95, 120, "#8d1228"), (335, 70, 95, "#5a0a1b"), (375, 45, 80, "#22050d")])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Rakesh Kumar, Senior .NET Full-Stack Engineer">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14030a"/><stop offset=".55" stop-color="#6d0f22"/><stop offset="1" stop-color="#d3213f"/></linearGradient>
  <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc857"/><stop offset=".5" stop-color="#ff5a4a"/><stop offset="1" stop-color="#dc143c"/></linearGradient>
  <radialGradient id="halo"><stop offset="0" stop-color="#ff5a4a" stop-opacity=".6"/><stop offset="1" stop-color="#ff5a4a" stop-opacity="0"/></radialGradient>
  <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#14030a" stop-opacity=".88"/><stop offset=".55" stop-color="#14030a" stop-opacity=".5"/><stop offset=".8" stop-color="#14030a" stop-opacity="0"/></linearGradient>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  <style>
    .t {{ font-family: {FONT}; }} .m {{ font-family: {MONO}; }}
    .halo {{ animation: halo 7s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes halo {{ 50% {{ transform: scale(1.14); }} }}
    .ember {{ animation: ember 9s linear infinite; }}
    @keyframes ember {{ 0% {{ transform: translate(0,0); opacity: 0; }} 15% {{ opacity: .95; }} 100% {{ transform: translate(46px,-330px); opacity: 0; }} }}
    {STILL}
  </style>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  <circle class="halo" cx="945" cy="185" r="250" fill="url(#halo)"/>
  <circle cx="945" cy="185" r="112" fill="url(#sun)"/>
  {ridges}
  <rect width="{W}" height="{H}" fill="url(#shade)"/>
  {embers(rng, 46)}
  <text x="64" y="92" class="m" font-size="17" fill="#ffb8ae">&gt; hello_world --from ThakurRakesh</text>
  <text x="60" y="176" class="t" font-size="76" font-weight="800" fill="#fff" letter-spacing="-1.5">Rakesh Kumar</text>
  <text x="64" y="224" class="t" font-size="27" font-weight="600" fill="#ffc9a3">Senior .NET Full-Stack Engineer</text>
  <text x="64" y="272" class="t" font-size="19" fill="#ffe4e1">8+ years of enterprise software, offline AI and secure systems</text>
  <text x="64" y="304" class="m" font-size="15" fill="#f3cfcd">C# · ASP.NET Core · Blazor · .NET MAUI · Azure · SQL · React</text>
</g>
</svg>'''


def divider():
    """Return the thin crimson line used between README sections."""
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="14" viewBox="0 0 1200 14" role="presentation">
<defs><linearGradient id="l" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dc143c" stop-opacity="0"/><stop offset=".5" stop-color="#dc143c"/><stop offset="1" stop-color="#dc143c" stop-opacity="0"/></linearGradient></defs>
<rect y="6" width="1200" height="2" fill="url(#l)"/>
<circle cy="7" r="4" fill="#ff5a4a"><animate attributeName="cx" values="200;1000;200" dur="12s" repeatCount="indefinite"/></circle>
</svg>'''


def footer():
    """Return the footer: the banner's ridges and embers with a closing line."""
    rng = random.Random(4)
    ridges = "".join(f'<path d="{ridge(rng, b, a, s)}" fill="{c}"/>' for b, a, s, c in
                     [(315, 45, 110, "#8d1228"), (345, 34, 90, "#5a0a1b"), (368, 20, 80, "#22050d")])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="150" viewBox="0 250 {W} 150" role="img" aria-label="Rakesh Kumar, building secure, offline-first software">
<defs>
  <linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d0f22"/><stop offset="1" stop-color="#d3213f"/></linearGradient>
  <clipPath id="c"><rect y="250" width="{W}" height="150" rx="22"/></clipPath>
  <style>.ember {{ animation: ember 9s linear infinite; }} @keyframes ember {{ 0% {{ opacity: 0; }} 15% {{ opacity: .9; }} 100% {{ transform: translate(20px,-140px); opacity: 0; }} }} {STILL}</style>
</defs>
<g clip-path="url(#c)">
  <rect y="250" width="{W}" height="150" fill="url(#f)"/>
  {ridges}{embers(rng, 24)}
  <text x="600" y="386" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="600" fill="#fff">Building secure, offline-first software</text>
</g>
</svg>'''


for name, make in (("banner", banner), ("divider", divider), ("footer", footer)):
    with open(os.path.join(ASSETS, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(make())
print("wrote banner, divider and footer")
