#!/usr/bin/env python3
import base64
import hashlib
import html
import json
import os
import random
import re
import time
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path


PAGE_SIZE = 1000
API_URL = "https://codeforces.com/api/user.status"
ACTIVITY_TIMEZONE = timezone(timedelta(hours=5, minutes=30))
ACTIVITY_WINDOW_DAYS = 365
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


def collect_activity(submissions):
    activity = Counter()
    for submission in submissions:
        timestamp = submission.get("creationTimeSeconds")
        if submission.get("verdict") == "OK" and timestamp:
            day = datetime.fromtimestamp(
                timestamp, tz=ACTIVITY_TIMEZONE
            ).date()
            activity[day] += 1
    return activity


def current_streak(activity, today=None):
    today = today or datetime.now(ACTIVITY_TIMEZONE).date()
    active_days = set(activity)
    if not active_days:
        return 0

    last_active = max(active_days)
    if (today - last_active).days > 1:
        return 0

    streak = 0
    day = last_active
    while day in active_days:
        streak += 1
        day -= timedelta(days=1)
    return streak


def render_activity_heatmap(activity, today=None):
    today = today or datetime.now(ACTIVITY_TIMEZONE).date()
    start = today - timedelta(days=ACTIVITY_WINDOW_DAYS - 1)
    start -= timedelta(days=(start.weekday() + 1) % 7)
    weeks = ((today - start).days // 7) + 1
    cell, gap = 11, 3
    step = cell + gap
    width = weeks * step + 45
    height = 7 * step + 42
    colors = ("#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39")
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        "<title id=\"title\">Codeforces accepted-submission activity</title>",
        '<desc id="desc">Daily accepted submissions over the past year.</desc>',
        '<style>text { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #57606a; font-size: 10px; }</style>',
        f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="8" fill="none" stroke="#d0d7de"/>',
    ]

    previous_month = None
    for week in range(weeks):
        week_start = start + timedelta(days=week * 7)
        if week_start.month != previous_month and week < weeks - 1:
            svg.append(
                f'<text x="{32 + week * step}" y="16">{week_start.strftime("%b")}</text>'
            )
            previous_month = week_start.month
        for weekday in range(7):
            day = week_start + timedelta(days=weekday)
            if day > today:
                continue
            count = activity.get(day, 0)
            level = 0 if count == 0 else 1 if count == 1 else 2 if count <= 3 else 3 if count <= 5 else 4
            x = 32 + week * step
            y = 22 + weekday * step
            svg.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{colors[level]}"><title>{day.isoformat()}: {count} accepted</title></rect>'
            )

    for weekday, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        svg.append(f'<text x="4" y="{30 + weekday * step}">{label}</text>')

    legend_x = width - 113
    legend_y = height - 14
    svg.append(f'<text x="{legend_x - 27}" y="{legend_y + 9}">Less</text>')
    for index, color in enumerate(colors):
        svg.append(
            f'<rect x="{legend_x + index * 13}" y="{legend_y}" width="10" height="10" rx="2" fill="{color}"/>'
        )
    svg.append(f'<text x="{legend_x + 69}" y="{legend_y + 9}">More</text>')
    svg.append("</svg>")
    return "\n".join(svg)


def render_rating_tags_chart(solved):
    ratings = Counter(
        item["rating"] if isinstance(item["rating"], int) else "Unrated"
        for item in solved.values()
    )
    tags = Counter(tag for item in solved.values() for tag in item["tags"])
    rating_rows = sorted(
        ratings.items(),
        key=lambda item: (
            item[0] if isinstance(item[0], int) else float("inf")
        ),
    )[:8]
    tag_rows = tags.most_common(8)
    rows = max(len(rating_rows), len(tag_rows), 1)
    width = 820
    height = rows * 25 + 52
    half = width // 2
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">',
        "<title id=\"title\">Solved problems by rating and tag</title>",
        '<style>.title { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; fill: #57606a; font-size: 12px; font-weight: 600; } .label { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; fill: #57606a; font-size: 11px; }</style>',
        f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="8" fill="none" stroke="#d0d7de"/>',
        '<text x="16" y="23" class="title">PROBLEMS BY RATING</text>',
        f'<text x="{half + 16}" y="23" class="title">TOP PROBLEM TAGS</text>',
        f'<line x1="{half}" y1="10" x2="{half}" y2="{height-10}" stroke="#d8dee4"/>',
    ]

    max_rating = max((count for _, count in rating_rows), default=1)
    for index, (rating, count) in enumerate(rating_rows):
        y = 37 + index * 25
        label = html.escape(str(rating))
        bar_width = max(6, int(count / max_rating * 190))
        svg.append(f'<text x="16" y="{y + 11}" class="label">{label}</text>')
        svg.append(
            f'<rect x="90" y="{y}" width="{bar_width}" height="14" rx="3" fill="#2da44e"/>'
        )
        svg.append(
            f'<text x="{98 + bar_width}" y="{y + 11}" class="label">{count}</text>'
        )

    max_tag = max((count for _, count in tag_rows), default=1)
    for index, (tag, count) in enumerate(tag_rows):
        y = 37 + index * 25
        x = half + 16
        label = html.escape(tag[:17] + ".." if len(tag) > 19 else tag)
        bar_width = max(6, int(count / max_tag * 190))
        svg.append(f'<text x="{x}" y="{y + 11}" class="label">{label}</text>')
        svg.append(
            f'<rect x="{x + 112}" y="{y}" width="{bar_width}" height="14" rx="3" fill="#2da44e"/>'
        )
        svg.append(
            f'<text x="{x + 120 + bar_width}" y="{y + 11}" class="label">{count}</text>'
        )

    if not rating_rows:
        svg.append('<text x="16" y="50" class="label">No rating data yet</text>')
    if not tag_rows:
        svg.append(
            f'<text x="{half + 16}" y="50" class="label">No tag data yet</text>'
        )
    svg.append("</svg>")
    return "\n".join(svg)


def markdown_escape(value):
    return str(value).replace("\\", "\\\\").replace("|", "\\|")


def problem_url(item):
    contest_id = item["contest_id"]
    if isinstance(contest_id, int) and contest_id >= 100000:
        return f"https://codeforces.com/gym/{contest_id}/problem/{item['index']}"
    return (
        f"https://codeforces.com/contest/{contest_id}/problem/{item['index']}"
    )


def render_readme(handle, solved, submissions, today=None):
    activity = collect_activity(submissions)
    today = today or datetime.now(ACTIVITY_TIMEZONE).date()
    recent = sorted(
        solved.values(), key=lambda entry: entry["timestamp"], reverse=True
    )

    def problem_row(item):
        problem_id = f"{item['contest_id']}{item['index']}"
        name = markdown_escape(item["name"]).replace("[", "\\[").replace("]", "\\]")
        tags = ", ".join(markdown_escape(tag) for tag in item["tags"])
        rating = markdown_escape(item["rating"] or "Unrated")
        code = f"[Code]({item['file'].as_posix()})" if item["file"] else "-"
        return (
            f"| [{problem_id} - {name}]({problem_url(item)}) | "
            f"{rating} | {tags} | {code} |"
        )

    accepted_count = sum(activity.values())
    active_days = sum(
        1 for day in activity if (today - day).days < ACTIVITY_WINDOW_DAYS
    )
    language_counts = Counter(
        item["language"] or "Unknown" for item in solved.values()
    )
    language_summary = ", ".join(
        f"{markdown_escape(language)} ({count})"
        for language, count in language_counts.most_common()
    )
    recent_rows = [problem_row(item) for item in recent[:8]]
    all_rows = [problem_row(item) for item in recent]
    handle_url = urllib.parse.quote(handle, safe="")

    return "\n".join(
        [
            "# Codeforces DSA Dashboard",
            "",
            f"**Codeforces profile:** [{markdown_escape(handle)}](https://codeforces.com/profile/{handle_url})",
            "",
            "| Unique problems solved | Accepted submissions | Active days (365d) | Current streak |",
            "| :---: | :---: | :---: | :---: |",
            f"| {len(solved)} | {accepted_count} | {active_days} | {current_streak(activity, today)} days |",
            "",
            '<p align="center"><img src="assets/codeforces-activity.svg" alt="Codeforces accepted-submission activity heatmap" width="100%"></p>',
            "",
            '<p align="center"><img src="assets/codeforces-stats.svg" alt="Solved problems by rating and tag" width="100%"></p>',
            "",
            f"**Languages:** {language_summary or 'No language data yet'}",
            "",
            "## Recent solves",
            "",
            "| Problem | Rating | Tags | Solution |",
            "| :--- | :---: | :--- | :---: |",
            *recent_rows,
            "",
            f"<details><summary>Browse all {len(solved)} solved problems</summary>",
            "",
            "| Problem | Rating | Tags | Solution |",
            "| :--- | :---: | :--- | :---: |",
            *all_rows,
            "",
            "</details>",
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

    assets = Path("assets")
    assets.mkdir(parents=True, exist_ok=True)
    activity = collect_activity(submissions)
    (assets / "codeforces-activity.svg").write_text(
        render_activity_heatmap(activity), encoding="utf-8"
    )
    (assets / "codeforces-stats.svg").write_text(
        render_rating_tags_chart(solved), encoding="utf-8"
    )
    Path("README.md").write_text(
        render_readme(handle, solved, submissions), encoding="utf-8"
    )
    print(
        f"Updated dashboard and solution files for {len(solved)} solved problems."
    )


def main():
    required = ("CF_HANDLE", "CF_API_KEY", "CF_API_SECRET")
    missing = [name for name in required if not os.environ.get(name, "").strip()]
    if missing:
        raise RuntimeError(f"Missing required GitHub secrets: {', '.join(missing)}")

    sync(*(os.environ[name].strip() for name in required))


if __name__ == "__main__":
    main()
