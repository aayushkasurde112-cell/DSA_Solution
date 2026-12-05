#!/usr/bin/env python3
import base64
import hashlib
import json
import os
import random
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path


PAGE_SIZE = 1000
API_URL = "https://codeforces.com/api/user.status"
EXTENSIONS = (
    ("c++", "cpp"),
    ("gnu c", "c"),
    ("python", "py"),
    ("pypy", "py"),
    ("java", "java"),
    ("kotlin", "kt"),
    ("rust", "rs"),
    ("go", "go"),
    ("javascript", "js"),
    ("c#", "cs"),
    ("ruby", "rb"),
)


def signed_status_url(handle, api_key, api_secret, offset):
    params = {
        "apiKey": api_key,
        "count": str(PAGE_SIZE),
        "from": str(offset),
        "handle": handle,
        "includeSources": "true",
        "time": str(int(time.time())),
    }
    query = urllib.parse.urlencode(
        sorted(params.items()), quote_via=urllib.parse.quote
    )
    rand = "".join(random.choices("abcdefghijklmnopqrstuvwxyz0123456789", k=6))
    signature = hashlib.sha512(
        f"{rand}/user.status?{query}#{api_secret}".encode()
    ).hexdigest()
    return f"{API_URL}?{query}&apiSig={rand}{signature}"


def fetch_page(handle, api_key, api_secret, offset):
    url = signed_status_url(handle, api_key, api_secret, offset)
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read())

    if data.get("status") != "OK":
        raise RuntimeError(f"Codeforces API error: {data.get('comment', data)}")
    return data.get("result", [])


def fetch_all_submissions(handle, api_key, api_secret):
    submissions = []
    offset = 1
    while True:
        page = fetch_page(handle, api_key, api_secret, offset)
        submissions.extend(page)
        if len(page) < PAGE_SIZE:
            return submissions
        offset += len(page)


def source_path(problem, language):
    contest_id = problem.get("contestId", "gym")
    index = problem.get("index", "")
    name = re.sub(r"[^a-zA-Z0-9_-]", "_", problem.get("name", "problem"))
    normalized_language = language.lower()
    extension = next(
        (ext for marker, ext in EXTENSIONS if marker in normalized_language),
        "txt",
    )
    return Path("Codeforces") / f"{contest_id}_{index}_{name}.{extension}"


def collect_solved(submissions):
    solved = {}
    for submission in submissions:
        if submission.get("verdict") != "OK":
            continue

        problem = submission.get("problem", {})
        contest_id = problem.get("contestId")
        index = problem.get("index")
        if contest_id is None or index is None:
            continue

        problem_id = f"{contest_id}{index}"
        language = submission.get("programmingLanguage", "")
        item = solved.setdefault(
            problem_id,
            {
                "contest_id": contest_id,
                "index": index,
                "name": problem.get("name", "Problem"),
                "rating": problem.get("rating", "Unrated"),
                "tags": problem.get("tags", []),
                "timestamp": submission.get("creationTimeSeconds", 0),
                "file": None,
                "source": None,
                "language": language,
            },
        )

        if item["source"] is None and "sourceBase64" in submission:
            item["source"] = base64.b64decode(submission["sourceBase64"]).decode(
                "utf-8", errors="replace"
            )
            item["file"] = source_path(problem, language)
            item["language"] = language

    return solved


def markdown_escape(value):
    return str(value).replace("\\", "\\\\").replace("|", "\\|")


def problem_url(item):
    contest_id = item["contest_id"]
    if isinstance(contest_id, int) and contest_id >= 100000:
        return f"https://codeforces.com/gym/{contest_id}/problem/{item['index']}"
    return (
        f"https://codeforces.com/contest/{contest_id}/problem/{item['index']}"
    )


def render_readme(handle, solved):
    rows = []
    for item in sorted(
        solved.values(), key=lambda entry: entry["timestamp"], reverse=True
    ):
        problem_id = f"{item['contest_id']}{item['index']}"
        name = markdown_escape(item["name"])
        tags = ", ".join(markdown_escape(tag) for tag in item["tags"])
        rating = item["rating"] if item["rating"] is not None else "Unrated"
        code = f"[Code]({item['file'].as_posix()})" if item["file"] else "-"
        rows.append(
            f"| [{problem_id} - {name}]({problem_url(item)}) | "
            f"{rating} | {tags} | {code} |"
        )

    return "\n".join(
        [
            f"# Codeforces Solutions ({handle})",
            "",
            f"**Total Unique Problems Solved:** {len(solved)}",
            "",
            "| Problem | Rating | Tags | Solution |",
            "| :--- | :---: | :--- | :---: |",
            *rows,
            "",
        ]
    )


def sync(handle, api_key, api_secret):
    submissions = fetch_all_submissions(handle, api_key, api_secret)
    solved = collect_solved(submissions)
    if not solved:
        raise RuntimeError(
            "Codeforces returned no accepted submissions; leaving README unchanged."
        )

    for item in solved.values():
        if item["file"] and item["source"] is not None:
            item["file"].parent.mkdir(parents=True, exist_ok=True)
            item["file"].write_text(item["source"], encoding="utf-8")

    Path("README.md").write_text(render_readme(handle, solved), encoding="utf-8")
    print(f"Updated README and solution files for {len(solved)} solved problems.")


def main():
    required = ("CF_HANDLE", "CF_API_KEY", "CF_API_SECRET")
    missing = [name for name in required if not os.environ.get(name, "").strip()]
    if missing:
        raise RuntimeError(f"Missing required GitHub secrets: {', '.join(missing)}")

    sync(*(os.environ[name].strip() for name in required))


if __name__ == "__main__":
    main()
