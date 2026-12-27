"""Generates the crimson pull request card for the profile README.

Run:  python3 tools/gen_pr_card.py   (reads tools/pr-stats.json, writes assets/pull-requests.svg)
Only totals are stored. Private repo names are never written.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "'Segoe UI','Inter',-apple-system,Helvetica,Arial,sans-serif"


def card(d):
    """Return the card SVG: big total, state split bar, and PRs opened per month."""
    def t(x, y, size, fill, text, weight=400, anchor="start"):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{text}</text>'

    out, x, width = [], 330, 420
    for key, label, colour in (("merged", "Merged", "#ff4d5e"), ("closed", "Closed", "#8d2a3c"), ("open", "Open", "#ffc857")):
        w = width * d[key] / d["total"]
        out.append(f'<rect x="{x:.1f}" y="112" width="{max(w - 2, 3):.1f}" height="16" fill="{colour}"/>')
        x += w
    for i, (key, label, colour) in enumerate((("merged", "Merged", "#ff4d5e"), ("closed", "Closed", "#8d2a3c"), ("open", "Open", "#ffc857"))):
        lx = 330 + i * 145
        out.append(f'<rect x="{lx}" y="166" width="12" height="12" rx="3" fill="{colour}"/>' + t(lx + 20, 177, 17, "#f3cfcd", label) + t(lx, 218, 34, "#fff", d[key], 700))
    top = max(n for _, n in d["months"])
    for i, (month, n) in enumerate(d["months"]):
        bx, h = 850 + i * 100, 115 * n / top
        out.append(f'<rect x="{bx}" y="{222 - h:.1f}" width="60" height="{h:.1f}" rx="4" fill="#ff4d5e"/>' + t(bx + 30, 212 - h, 18, "#fff", n, 700, "middle") + t(bx + 30, 246, 16, "#f3cfcd", month, 400, "middle"))
    label = f'{d["total"]} pull requests across {d["repos"]} repos: {d["merged"]} merged, {d["closed"]} closed, {d["open"]} open, as of {d["asOf"]}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="280" viewBox="0 0 1200 280" role="img" aria-label="{label}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14030a"/><stop offset=".6" stop-color="#3a0714"/><stop offset="1" stop-color="#5a0a1b"/></linearGradient></defs>
<g font-family="{FONT}">
<rect x="1" y="1" width="1198" height="278" rx="18" fill="url(#bg)" stroke="#dc143c" stroke-width="2"/>
{t(48, 58, 20, "#ffc9a3", "Pull requests", 600)}{t(48, 164, 104, "#fff", d["total"], 800)}{t(48, 204, 18, "#f3cfcd", f"across {d['repos']} repos")}{t(48, 246, 15, "#d9a5a5", f"As of {d['asOf']}")}
{t(330, 58, 20, "#ffc9a3", f"{round(100 * d['merged'] / d['total'])}% merged", 600)}{t(850, 58, 20, "#ffc9a3", "Opened per month", 600)}
{"".join(out)}
</g></svg>'''


with open(os.path.join(ROOT, "tools", "pr-stats.json"), encoding="utf-8") as f:
    stats = json.load(f)
assert stats["merged"] + stats["closed"] + stats["open"] == stats["total"], "PR states must add up to the total"
with open(os.path.join(ROOT, "assets", "pull-requests.svg"), "w", encoding="utf-8") as f:
    f.write(card(stats))
print("wrote pull request card")
