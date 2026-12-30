#!/usr/bin/env python3
"""Checks the entries of README.md. Needs only Python.

  check.py format      order, form and duplicates; works without a network
  check.py projects    archived, moved and abandoned projects; needs GITHUB_TOKEN

Both print one line for each problem, as Markdown, and exit 1 if there is any.
"""
import datetime
import json
import os
import re
import sys
import urllib.request

ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)(?P<year> \(\d{4}\))? - (?P<text>.+)$")
LICENSE = re.compile(r"(?<=\.) `([A-Za-z0-9.+ -]+)`\.$")
REPO = re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")

# Sections that are not in alphabetical order.
BY_YEAR = {"How companies handle it", "Research", "Background", "Books and talks"}
FREE = {"Introductions"}

STALE_DAYS = 2 * 365

# Projects that may go without changes, and why.
FINISHED = {
    "sembi-oss/junitxml": "describes a format that does not change",
}


def entries(path):
    """Yields (section, line number, line) for each entry."""
    section = None
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, 1):
            line = line.rstrip("\n")
            if m := re.match(r"^#{2,3} (.+)$", line):
                section = m[1]
            elif line.startswith("- ") and section not in (None, "Contents"):
                yield section, number, line


def check_format(path):
    problems, seen, last = [], {}, {}
    for section, number, line in entries(path):
        m = ENTRY.match(line)
        if not m:
            problems.append(f"- Line {number}: write it as `- [Name](https://example.com) - What it does.`")
            continue
        name, url, text = m["name"], m["url"], m["text"]
        if not LICENSE.sub("", text).endswith("."):
            problems.append(f"- Line {number}: the description of {name} must end with a period.")
        if re.search("[\u2013\u2014]", line):
            problems.append(f"- Line {number}: use a plain hyphen, comma or colon instead of a dash.")
        if REPO.match(url) and not LICENSE.search(text) and section not in {"Research", "Introductions", "Formats and converters"}:
            problems.append(f"- Line {number}: add the license of {name} at the end, such as `` `MIT`. ``")
        key = url.rstrip("/").lower()
        if key in seen:
            problems.append(f"- Line {number}: {name} is already in line {seen[key]}.")
        seen[key] = number
        if section in FREE:
            continue
        if section in BY_YEAR:
            if not m["year"]:
                continue
            order, rule = m["year"], "the year"
        else:
            order, rule = name.lstrip(".").casefold(), "the alphabet"
        if section in last and order < last[section][0]:
            problems.append(f"- Line {number}: {name} belongs before {last[section][1]}, by {rule}.")
        else:
            last[section] = order, name
    return problems


def check_projects(path):
    wanted = {}
    for _, number, line in entries(path):
        m = ENTRY.match(line)
        if m and (r := REPO.match(m["url"])):
            wanted[f"{r[1]}/{r[2]}"] = number, LICENSE.search(m["text"])
    names = list(wanted)
    fields = "nameWithOwner isArchived licenseInfo { spdxId } defaultBranchRef { target { ... on Commit { committedDate } } }"
    query = "{" + " ".join(
        f"r{i}: repository(owner: {json.dumps(n.split('/')[0])}, name: {json.dumps(n.split('/')[1])}) {{ {fields} }}"
        for i, n in enumerate(names)) + "}"
    request = urllib.request.Request(
        "https://api.github.com/graphql", json.dumps({"query": query}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "list-check"})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response).get("data") or {}
    problems, now = [], datetime.datetime.now(datetime.timezone.utc)
    for i, name in enumerate(names):
        number, license_text = wanted[name]
        repo, at = data.get(f"r{i}"), f"[{name}](https://github.com/{name}) (line {number})"
        if repo is None:
            problems.append(f"- {at} does not exist any more, or is private.")
            continue
        if repo["nameWithOwner"].lower() != name.lower():
            problems.append(f"- {at} moved to https://github.com/{repo['nameWithOwner']}.")
        if repo["isArchived"]:
            problems.append(f"- {at} is archived.")
        else:
            # Not pushedAt, which also changes when a bot pushes a branch.
            commit = repo["defaultBranchRef"]["target"]["committedDate"]
            changed = datetime.datetime.fromisoformat(commit.replace("Z", "+00:00"))
            if (now - changed).days > STALE_DAYS and name not in FINISHED:
                problems.append(f"- {at} had no change since {changed:%B %Y}.")
        spdx = (repo["licenseInfo"] or {}).get("spdxId")
        if license_text and spdx not in (None, "NOASSERTION"):
            listed = license_text[1]
            if not spdx.startswith(listed):
                problems.append(f"- {at} has the license {spdx}, but the list says {listed}.")
    return problems


def main():
    checks = {"format": check_format, "projects": check_projects}
    if len(sys.argv) != 2 or sys.argv[1] not in checks:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    problems = checks[sys.argv[1]](os.path.join(os.path.dirname(__file__), "..", "README.md"))
    print("\n".join(problems))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
