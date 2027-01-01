import json, sys, urllib.request

USER = "pranav__7124"
OUT = "assets/leetcode.svg"
QUERY = """query($u:String!){matchedUser(username:$u){profile{ranking}
submitStatsGlobal{acSubmissionNum{difficulty count}}}
allQuestionsCount{difficulty count}}"""


def fetch():
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        headers={"Content-Type": "application/json", "Referer": "https://leetcode.com",
                 "User-Agent": "Mozilla/5.0"})
    d = json.load(urllib.request.urlopen(req, timeout=30))["data"]
    solved = {x["difficulty"]: x["count"] for x in d["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]}
    total = {x["difficulty"]: x["count"] for x in d["allQuestionsCount"]}
    return solved, total, d["matchedUser"]["profile"]["ranking"]


def svg(solved, total, rank):
    bar = [("EASY", "Easy", "#2ee6c5"), ("MEDIUM", "Medium", "#ffb800"), ("HARD", "Hard", "#ff4a57")]
    parts = []
    for i, (lab, key, col) in enumerate(bar):
        y = 62 + i * 34
        n, t = solved.get(key, 0), max(total.get(key, 1), 1)
        w = max(4, round(350 * n / t)) if n else 4
        parts.append(
            f'<text x="360" y="{y+4}" class="s" fill="{col}">{lab}</text>'
            f'<rect x="450" y="{y-8}" width="350" height="10" fill="#263044"/>'
            f'<rect x="420" y="{y-8}" width="{w}" height="10" fill="{col}"/>'
            f'<text x="812" y="{y+4}" class="s" fill="#f4f1ea" text-anchor="start">{n}</text>')
    r = f"{rank:,}" if rank else "-"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 170" width="900" height="170" role="img" aria-label="LeetCode: {solved.get('All',0)} problems solved">
<style>.s{{font:700 11px 'Segoe UI',Arial,sans-serif;letter-spacing:2px}}.n{{font:italic 800 64px Impact,'Arial Narrow',sans-serif;fill:#f4f1ea}}.t{{font:italic 800 22px Impact,'Arial Narrow',sans-serif;fill:#f4f1ea;letter-spacing:1px}}</style>
<rect width="900" height="170" fill="#0b0f16"/>
<path d="M22 10H858L878 30V160H42L22 140Z" fill="#121926" stroke="#263044" stroke-width="2"/>
<rect x="22" y="10" width="5" height="130" fill="#ffb800"/>
<text x="56" y="44" class="s" fill="#ffb800">LEETCODE</text>
<text x="54" y="112" class="n">{solved.get('All',0)}</text>
<text x="56" y="136" class="s" fill="#8b97a8">PROBLEMS SOLVED</text>
<text x="210" y="44" class="s" fill="#ff4a57">GLOBAL RANK</text>
<text x="210" y="78" class="t">{r}</text>
{''.join(parts)}
</svg>'''


if __name__ == "__main__":
    try:
        s, t, r = fetch()
    except Exception as e:
        print("LeetCode fetch failed, keeping the current card:", e)
        sys.exit(0)
    open(OUT, "w").write(svg(s, t, r))
    print("ok", s)
