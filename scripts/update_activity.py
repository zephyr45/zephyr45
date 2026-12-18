"""Refresh public upstream PR activity using only the Python standard library."""

import html
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = "zephyr45"
START, END = "<!-- ACTIVITY:START -->", "<!-- ACTIVITY:END -->"


def search(qualifier):
    items = []
    for page in range(1, 11):
        query = urlencode({
            "q": f"author:{USER} is:pr is:public -user:{USER} {qualifier}",
            "sort": "updated", "order": "desc", "per_page": 100, "page": page,
        })
        headers = {"Accept": "application/vnd.github+json", "User-Agent": f"{USER}-profile"}
        if os.environ.get("GH_TOKEN"):
            headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
        request = Request(f"https://api.github.com/search/issues?{query}", headers=headers)
        with urlopen(request, timeout=30) as response:
            data = json.load(response)
        if data.get("incomplete_results") or data["total_count"] > 1000:
            raise RuntimeError("Search is incomplete; keeping the previous profile snapshot.")
        items.extend(data["items"])
        if len(items) >= data["total_count"]:
            return items
    raise RuntimeError("Search pagination did not complete.")


def safe_text(value):
    value = html.escape(" ".join(value.split()), quote=False)
    return re.sub(r"([\\`*_{\[\]}()!|])", r"\\\1", value)


def render(merged, opened):
    repositories = {item["repository_url"] for item in merged}
    counts = [len(merged), len(repositories), len(opened)]
    labels = ["MERGED PULL REQUESTS", "REPOS WITH MERGED WORK", "OPEN PULL REQUESTS"]
    colors = ["#c4b5fd", "#5eead4", "#93c5fd"]
    cards = []
    for index, (count, label, color) in enumerate(zip(counts, labels, colors)):
        x = index * 324
        cards.append(f'''<g transform="translate({x},0)">
  <rect x="1" y="1" width="310" height="124" rx="12" fill="#111e2d" stroke="#2a3b4d"/>
  <text x="24" y="60" fill="{color}" font-size="40" font-weight="700">{count}</text>
  <text x="24" y="98" fill="#cbd5e1" font-size="12" letter-spacing="1">{label}</text>
</g>''')
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="126" viewBox="0 0 960 126" role="img">\n'
    svg += f'<title>{counts[0]} merged pull requests across {counts[1]} upstream repositories; {counts[2]} open pull requests</title>\n'
    svg += '<g font-family="Segoe UI, Arial, sans-serif">' + "\n".join(cards) + '</g>\n</svg>\n'
    text = [
        '<img src="assets/activity.svg" alt="Public upstream contribution activity" width="100%" />',
        "",
        f"**{counts[0]} merged PRs** across **{counts[1]} upstream repositories** · **{counts[2]} open PRs**",
        "",
        f"<details>\n<summary>Open pull requests ({counts[2]})</summary>",
        "",
    ]
    if opened:
        text += ["| Project | Pull request | Status |", "| :--- | :--- | :--- |"]
        for item in opened[:4]:
            repo = item["repository_url"].split("/repos/", 1)[1]
            url = item["html_url"]
            if not url.startswith(f"https://github.com/{repo}/pull/"):
                raise ValueError("Unexpected pull request URL")
            status = "Draft" if item.get("draft") else "Open"
            title = safe_text(re.sub(r"^(?:\[[^\]]+\]\s*)+", "", item["title"]))
            text.append(f"| {safe_text(repo)} | [{title} (#{item['number']})]({url}) | {status} |")
    else:
        text.append("No open upstream pull requests right now.")
    text += ["", "</details>", "", "[View all contributions and live status](https://github.com/search?q=author%3Azephyr45+is%3Apr+-user%3Azephyr45&type=pullrequests)"]
    return "\n".join(text), svg


def main():
    merged = search("is:merged")
    opened = search("is:open")
    content, svg = render(merged, opened)
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf-8")
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected exactly one activity section")
    before, rest = readme.split(START)
    _, after = rest.split(END)
    updated = before + START + "\n" + content + "\n" + END + after
    path.write_text(updated, encoding="utf-8", newline="\n")
    (ROOT / "assets/activity.svg").write_text(svg, encoding="utf-8", newline="\n")
    print(f"Activity refreshed: {len(merged)} merged; {len(opened)} open upstream PRs.")


if __name__ == "__main__":
    main()
