"""Write a 7-day build summary (totals only) into README.md.

Counts commits authored by the profile owner in the last 7 days across the
repositories the STATS_TOKEN can read. Only totals are published: no
repository names, commit messages or code. Without a token the line is
left unchanged.
"""
import datetime as dt
import json
import os
import pathlib
import re
import urllib.request

START, END = "<!-- STATS:START -->", "<!-- STATS:END -->"
API = "https://api.github.com"
OWNER = "Rebeckya"
PROFILE_REPO = f"{OWNER}/{OWNER}"


def get(url: str, token: str):
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def paged(url: str, token: str):
    page = 1
    while True:
        sep = "&" if "?" in url else "?"
        batch = get(f"{url}{sep}per_page=100&page={page}", token)
        if not batch:
            return
        yield from batch
        if len(batch) < 100:
            return
        page += 1


def main() -> None:
    token = os.environ.get("STATS_TOKEN", "").strip()
    if not token:
        print("STATS_TOKEN not set; leaving the stats line unchanged.")
        return
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    commits, active = 0, 0
    for repo in paged(f"{API}/user/repos?affiliation=owner", token):
        if repo["archived"] or repo["full_name"] == PROFILE_REPO:
            continue
        try:
            n = sum(1 for _ in paged(
                f"{API}/repos/{repo['full_name']}/commits?author={OWNER}&since={since}", token))
        except urllib.error.HTTPError as err:
            if err.code == 409:  # empty repository
                continue
            raise
        if n:
            commits += n
            active += 1
    line = (f"**Last 7 days:** {commits} commit{'s' if commits != 1 else ''} across "
            f"{active} private project{'s' if active != 1 else ''}")
    block = f"{START}\n{line}\n{END}"
    readme = pathlib.Path("README.md")
    text = readme.read_text(encoding="utf-8")
    if START not in text:
        raise SystemExit("Stats markers not found in README.md")
    readme.write_text(re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S),
                      encoding="utf-8")
    print(block)


if __name__ == "__main__":
    main()
