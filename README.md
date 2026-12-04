# Study-Tracker
# Weekly Study Time Tracker

A menu-driven Python command-line application that helps students track weekly study sessions across subjects and days (1–7, where `1` is Monday).

## Features
- **Add a Session:** Record a session with `day` (`1`–`7`), `subject`, and `minutes` (positive integer) with input validation.
- **View Saved Sessions:** Display all recorded sessions in both CSV-style (`day,subject,minutes`) and readable table formats.
- **Show Summary:** View total sessions, total study time (in minutes and `Xh Ym`), subject breakdowns with percentages, and day-by-day totals (`1`–`7`).
- **Display Charts:** Render terminal bar charts by subject and by day, and launch `matplotlib` bar charts when installed.
- **Exit:** Cleanly exit the menu loop.
- **Sample Data:** Preloaded with 12 sample sessions across `Python`, `Math`, and `Physics` spanning days `1` through `5`.

## Requirements
- Python 3.10+
- Optional: `matplotlib` (`pip install matplotlib`) for graphical bar charts

## How to Run
```bash
python study_tracker.py
