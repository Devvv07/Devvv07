#!/usr/bin/env python3
"""Fetch public GitHub contribution-day cells without a personal access token."""
import json
import os
from pathlib import Path
from datetime import date, timedelta
import requests
from bs4 import BeautifulSoup

USERNAME = os.environ.get("GITHUB_USERNAME", "devvv07")
URL = f"https://github.com/users/{USERNAME}/contributions"
headers = {"User-Agent": "Mozilla/5.0 (compatible; profile-readme-generator/1.0)"}
response = requests.get(URL, headers=headers, timeout=30)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
cells = soup.select("td.ContributionCalendar-day[data-date], rect.ContributionCalendar-day[data-date]")
days = []
for cell in cells:
    day = cell.get("data-date")
    level = cell.get("data-level", "0")
    if not day:
        continue
    try:
        level = max(0, min(4, int(level)))
    except ValueError:
        level = 0
    title = cell.get("aria-label") or cell.get("data-count") or ""
    days.append({"date": day, "level": level, "label": str(title)})

if not days:
    raise SystemExit("No contribution cells found. GitHub may have changed its HTML or the profile is unavailable.")

days.sort(key=lambda item: item["date"])
counts = []
for item in days:
    # aria-label often resembles '12 contributions on 2026-01-01'
    import re
    match = re.search(r"(\d+) contribution", item["label"])
    item["count"] = int(match.group(1)) if match else (1 if item["level"] else 0)
    counts.append(item["count"])

today = date.today()
active_dates = {date.fromisoformat(d["date"]) for d in days if d["count"] > 0}
streak = 0
cursor = today
if cursor not in active_dates:
    cursor -= timedelta(days=1)
while cursor in active_dates:
    streak += 1
    cursor -= timedelta(days=1)

payload = {
    "username": USERNAME,
    "generated_on": today.isoformat(),
    "total": sum(counts),
    "current_streak": streak,
    "days": days
}
Path("data").mkdir(exist_ok=True)
Path("data/contributions.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
print(f"Saved {len(days)} days; total contributions in returned calendar: {payload['total']}")
