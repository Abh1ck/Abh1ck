"""Refresh the recent_pushes block in README.md from the GitHub API."""
import json, os, re, urllib.request

USER = "Abh1ck"
req = urllib.request.Request(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30")
if os.getenv("GITHUB_TOKEN"):
    req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
with urllib.request.urlopen(req, timeout=30) as r:
    repos = json.load(r)

lines = []
for repo in repos:
    if repo["fork"] or repo["name"].lower() == USER.lower() or not repo["size"]:
        continue
    desc = (repo["description"] or "").strip()
    desc = desc[:80] + "…" if len(desc) > 80 else desc
    lines.append(f"- [{repo['name']}]({repo['html_url']})" + (f" — {desc}" if desc else "") + f" · {repo['pushed_at'][:10]}")
    if len(lines) == 3:
        break

if lines:
    text = open("README.md", encoding="utf-8").read()
    block = "<!-- recent_pushes starts -->\n\n" + "\n".join(lines) + "\n\n<!-- recent_pushes ends -->"
    text = re.sub(r"<!-- recent_pushes starts -->.*?<!-- recent_pushes ends -->", lambda _: block, text, flags=re.S)
    open("README.md", "w", encoding="utf-8").write(text)
