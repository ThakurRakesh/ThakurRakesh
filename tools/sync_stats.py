"""Builds the live activity card: contributions, commits and pull requests.

Run:  python3 tools/sync_stats.py OUT.svg   (needs the GitHub CLI, `gh`)

How it works
- PROFILE_TOKEN set: reads commits and pull requests from every repo the token can see.
- PROFILE_TOKEN missing or expired: uses the last saved numbers in tools/stats.json and shows their date.
- Contributions always come from GitHub. Without PROFILE_TOKEN that is the number visitors see.
Only totals are written. Private repo names are never saved, drawn or logged.
"""
import json
import os
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

USER = "ThakurRakesh"
SAVED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stats.json")
FONT = "'Segoe UI','Inter',-apple-system,Helvetica,Arial,sans-serif"
NOW = datetime.now(ZoneInfo("Asia/Kolkata"))
STAMP = f"{NOW.day} {NOW:%b %Y, %I:%M %p} IST"


def gh(*args, token=None):
    """Call `gh api` and return the parsed JSON. Raises RuntimeError when GitHub refuses the call."""
    env = dict(os.environ, **({"GH_TOKEN": token} if token else {}))
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"gh api failed with exit code {r.returncode}")
    return json.loads(r.stdout)


def last_months(n):
    """Return the last n months as (label, 'YYYY-MM'), oldest first."""
    y, m, out = NOW.year, NOW.month, []
    for _ in range(n):
        out.append((datetime(y, m, 1).strftime("%b"), f"{y}-{m:02d}"))
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    return out[::-1]


def fetch_work(token):
    """Count commits and pull requests in the user's own repos, private ones included."""
    base = f"author:{USER} user:{USER}"

    def count(kind, extra=""):
        return gh("-X", "GET", f"search/{kind}", "-f", f"q={base}{extra}", "-f", "per_page=1", token=token)["total_count"]

    total, merged, is_open = count("issues", " type:pr"), count("issues", " type:pr is:merged"), count("issues", " type:pr is:open")
    months = [[label, count("issues", f" type:pr created:{ym}-01..{ym}-31" if ym[5:] in ("01", "03", "05", "07", "08", "10", "12")
                            else f" type:pr created:{ym}-01..{ym}-{'28' if ym[5:] == '02' else '30'}")] for label, ym in last_months(3)]
    return {"asOf": STAMP, "commits": count("commits"), "total": total, "merged": merged, "open": is_open,
            "closed": total - merged - is_open, "months": months}


def fetch_contributions(token):
    """Return the contribution total for the last year, as GitHub shows it to this token."""
    q = f'query={{user(login:"{USER}"){{contributionsCollection{{contributionCalendar{{totalContributions}}}}}}}}'
    return gh("graphql", "-f", q, token=token)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]


def card(d):
    """Return the crimson SVG: three totals, the pull request split, and pull requests per month."""
    def t(x, y, size, fill, text, weight=400, anchor="start"):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{text}</text>'

    out = []
    for x, name, value, note in ((48, "Contributions", d["contributions"], "in the last year"), (330, "Commits", d["commits"], "in my repos"),
                                 (590, "Pull requests", d["total"], f"{round(100 * d['merged'] / max(d['total'], 1))}% merged")):
        out.append(t(x, 54, 20, "#ffc9a3", name, 600) + t(x, 128, 72, "#fff", f"{value:,}", 800) + t(x, 160, 17, "#f3cfcd", note))
    x = 48
    for i, (key, label, colour) in enumerate((("merged", "merged", "#ff4d5e"), ("closed", "closed", "#8d2a3c"), ("open", "open", "#ffc857"))):
        w = 740 * d[key] / max(d["total"], 1)
        out.append(f'<rect x="{x:.1f}" y="200" width="{max(w - 2, 0):.1f}" height="14" fill="{colour}"/>')
        out.append(f'<rect x="{48 + i * 160}" y="234" width="12" height="12" rx="3" fill="{colour}"/>' + t(68 + i * 160, 246, 17, "#f3cfcd", f"{d[key]} {label}"))
        x += w
    out.append(t(48, 286, 15, "#d9a5a5", f"Contributions updated {STAMP}. Commits and pull requests: {d['asOf']}."
                 if d["asOf"] != STAMP else f"Updated {STAMP}"))
    out.append(t(880, 54, 20, "#ffc9a3", "Pull requests per month", 600))
    top = max([n for _, n in d["months"]] + [1])
    for i, (month, n) in enumerate(d["months"]):
        bx, h = 880 + i * 96, 130 * n / top
        out.append(f'<rect x="{bx}" y="{246 - h:.1f}" width="60" height="{h:.1f}" rx="4" fill="#ff4d5e"/>' + t(bx + 30, 236 - h, 18, "#fff", n, 700, "middle") + t(bx + 30, 270, 16, "#f3cfcd", month, 400, "middle"))
    label = f"{d['contributions']} contributions in the last year, {d['commits']} commits, {d['total']} pull requests with {d['merged']} merged"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-label="{label}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14030a"/><stop offset=".6" stop-color="#3a0714"/><stop offset="1" stop-color="#5a0a1b"/></linearGradient></defs>
<g font-family="{FONT}"><rect x="1" y="1" width="1198" height="308" rx="18" fill="url(#bg)" stroke="#dc143c" stroke-width="2"/>
{"".join(out)}
</g></svg>'''


def main():
    """Fetch what the tokens allow, fall back to saved numbers, then write the card."""
    with open(SAVED, encoding="utf-8") as f:
        data = json.load(f)
    token = os.environ.get("PROFILE_TOKEN")
    if token or "--save" in sys.argv:
        try:
            data.update(fetch_work(token))
        except (RuntimeError, KeyError, ValueError) as e:
            print(f"::warning::Commits and pull requests not refreshed ({e}). Check that PROFILE_TOKEN is valid.")
    else:
        print("::notice::PROFILE_TOKEN is not set, so commits and pull requests use the saved numbers.")
    for candidate in ([token] if token else []) + [None]:
        try:
            data["contributions"] = fetch_contributions(candidate)
            break
        except (RuntimeError, KeyError, TypeError, ValueError) as e:
            print(f"::warning::Contributions not refreshed ({e}).")
    if "--save" in sys.argv:
        with open(SAVED, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        f.write(card(data))
    print(f"card: {data['contributions']} contributions, {data['commits']} commits, {data['total']} pull requests")


if __name__ == "__main__":
    main()
