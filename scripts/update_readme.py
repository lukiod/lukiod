import json
import os
import re
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime

TOKEN = os.environ["GITHUB_TOKEN"]
QUERY = "author:lukiod+type:pr+is:merged"

START = "<!-- MERGED-PRS:START -->"
END = "<!-- MERGED-PRS:END -->"

_public = {}


def is_public(repo):
    """Only link PRs a visitor can open: private repos 404 for everyone else.

    The search index is scoped to the token, so a token with more access (a
    local run with a personal token) would otherwise list repos the README
    cannot link to.
    """
    if repo not in _public:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}",
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Accept": "application/vnd.github+json",
            },
        )
        try:
            _public[repo] = not json.load(urllib.request.urlopen(req))["private"]
        except urllib.error.HTTPError:
            _public[repo] = False
    return _public[repo]


merged = []
for page in range(1, 6):  # 500 results is generous headroom over real history
    url = (
        f"https://api.github.com/search/issues?q={QUERY}"
        f"&sort=updated&order=desc&per_page=100&page={page}"
    )
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
        },
    )
    items = json.load(urllib.request.urlopen(req))["items"]
    if not items:
        break

    for item in items:
        repo = "/".join(item["repository_url"].split("/")[-2:])
        merged_at = item.get("pull_request", {}).get("merged_at")
        if not merged_at:
            continue
        if repo.startswith("MershLab/") or repo.startswith("lukiod/"):
            continue
        if not is_public(repo):
            continue
        merged.append(
            {
                "repo": repo,
                "title": " ".join(item["title"].split()).replace("|", r"\|"),
                "url": item["html_url"],
                "date": datetime.fromisoformat(merged_at.replace("Z", "+00:00")),
            }
        )

    if len(items) < 100:
        break


def bar(n, peak):
    return "\u2588" * max(1, round(n / peak * 12))


lines = []
if merged:
    by_year = defaultdict(list)
    for pr in merged:
        by_year[pr["date"].year].append(pr)

    years = sorted(by_year, reverse=True)  # newest first
    repos = len({pr["repo"] for pr in merged})
    span = f"{years[-1]} \u2192 {years[0]}" if len(years) > 1 else str(years[0])

    lines.append(
        f"**{len(merged)} merged PRs** across **{repos} repos** \u00b7 {span}"
    )
    lines.append("")
    peak = max(len(by_year[y]) for y in years)
    lines.append(
        "<sub>"
        + " &nbsp;\u00b7&nbsp; ".join(
            f"`{y}` {bar(len(by_year[y]), peak)} {len(by_year[y])}"
            for y in sorted(years)
        )
        + "</sub>"
    )
    lines.append("")

    for year in years:
        rows = sorted(by_year[year], key=lambda pr: pr["date"], reverse=True)
        # current year open, older years collapsed
        lines.append(f"<details{' open' if year == years[0] else ''}>")
        lines.append(
            f"<summary><b>{year}</b> \u2014 {len(rows)} merged PR"
            f"{'' if len(rows) == 1 else 's'}</summary>"
        )
        lines.append("")
        lines.append("| Merged | Repo | What it was |")
        lines.append("|:--|:--|:--|")
        for pr in rows:
            day = f"{pr['date']:%b} {pr['date'].day}"
            lines.append(f"| {day} | [{pr['repo']}]({pr['url']}) | {pr['title']} |")
        lines.append("")
        lines.append("</details>")
        lines.append("")
else:
    lines.append("_No merged PRs found yet._")

block = f"{START}\n" + "\n".join(lines).rstrip() + f"\n{END}"

with open("README.md") as f:
    content = f.read()

new_content = re.sub(
    r"<!-- MERGED-PRS:START -->.*<!-- MERGED-PRS:END -->",
    lambda _: block,
    content,
    flags=re.DOTALL,
)

with open("README.md", "w") as f:
    f.write(new_content)
