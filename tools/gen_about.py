"""Generates the crimson code window used in About Me.

Run:  python3 tools/gen_about.py   (writes assets/about.svg and prints the alt text)
Edit PROPS to change what it says.
"""
import html
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "about.svg")
MONO = "'Cascadia Code','JetBrains Mono',Consolas,'DejaVu Sans Mono',monospace"
KEY, NAME, TEXT, MARK = "#ff7a88", "#ffd9a0", "#ffe4e1", "#c98a8a"
STEP, SIZE = 27, 17

# name, value. A list becomes an array with one item group per line. None is a blank line.
PROPS = [
    ("Role", "Senior .NET Full-Stack Engineer"),
    ("Experience", "8+ years, including leading teams"),
    None,
    ("Certifications", [["Claude Certified Architect - Professional"],
                        ["Claude Certified Developer - Foundations"],
                        ["Claude Certified Associate - Foundations"]]),
    None,
    ("Strengths", [["ASP.NET Core", "Web API", "Blazor", ".NET MAUI"],
                   ["SQL", "Azure", "System design", "Security"]]),
    ("Industries", [["ERP", "Healthcare", "Banking", "CRM", "Pharma"],
                    ["Retail", "Education", "Travel"]]),
    None,
    ("BuildingNow", [["Local LLMs and AI agents", "Post-quantum APIs"],
                     ["Learning apps", "Cross-platform games"]]),
    ("OpenTo", "Enterprise .NET, offline AI and secure systems"),
]


def span(text, colour):
    """Return one coloured piece of code."""
    return f'<tspan fill="{colour}">{html.escape(text)}</tspan>'


def quoted(items):
    """Return items as a coloured, comma-separated list of C# strings."""
    return span(", ", MARK).join(span(f'"{i}"', TEXT) for i in items)


def code_lines():
    """Turn PROPS into coloured C# lines. Purpose: one place that lays the class out."""
    out = [span("public sealed class ", KEY) + span("RakeshKumar", NAME) + span(" : ", MARK) + span("SeniorEngineer", NAME), span("{", MARK)]
    for p in PROPS:
        if p is None:
            out.append("")
            continue
        name, value = p
        if isinstance(value, str):
            out.append(span("    public string ", KEY) + span(name, NAME) + span(" => ", MARK) + quoted([value]) + span(";", MARK))
            continue
        out.append(span("    public string[] ", KEY) + span(name, NAME) + span(" => [", MARK))
        for i, group in enumerate(value):
            out.append(span("        ", MARK) + quoted(group) + (span(",", MARK) if i < len(value) - 1 else ""))
        out.append(span("    ];", MARK))
    return out + [span("}", MARK)]


def alt():
    """Return the same facts as plain text, for screen readers."""
    parts = []
    for p in filter(None, PROPS):
        v = p[1] if isinstance(p[1], str) else ", ".join(i for g in p[1] for i in g)
        parts.append(f"{p[0]}: {v}")
    return html.escape(". ".join(parts), quote=True)


lines = code_lines()
h = 88 + len(lines) * STEP
body = "".join(f'<text x="72" y="{84 + i * STEP}" xml:space="preserve">{l}</text><text x="44" y="{84 + i * STEP}" text-anchor="end" fill="#8d4a55" font-size="14">{i + 1}</text>'
               for i, l in enumerate(lines))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}" role="img" aria-label="{alt()}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14030a"/><stop offset=".6" stop-color="#2c0610"/><stop offset="1" stop-color="#5a0a1b"/></linearGradient>
<clipPath id="c"><rect width="900" height="{h}" rx="16"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="900" height="{h}" fill="url(#bg)"/>
<path d="M0 {h} V{h - 60} L130 {h - 130} L230 {h - 70} L380 {h - 150} L520 {h - 60} L680 {h - 170} L790 {h - 90} L900 {h - 150} V{h} Z" fill="#dc143c" fill-opacity=".10"/>
<rect width="900" height="44" fill="#3a0714"/>
<circle cx="26" cy="22" r="6" fill="#ff4d5e"/><circle cx="46" cy="22" r="6" fill="#ffb25e"/><circle cx="66" cy="22" r="6" fill="#ffd9a0"/>
<text x="450" y="27" text-anchor="middle" font-family="{MONO}" font-size="14" fill="#f3cfcd">RakeshKumar.cs</text>
<g font-family="{MONO}" font-size="{SIZE}">{body}</g></g>
<rect x="1" y="1" width="898" height="{h - 2}" rx="15" fill="none" stroke="#dc143c" stroke-width="2"/></svg>'''
with open(OUT, "w", encoding="utf-8") as f:
    f.write(svg)
print(alt())
