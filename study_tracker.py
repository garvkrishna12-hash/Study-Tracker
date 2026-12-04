from collections import defaultdict

DAY_NAMES = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}

SAMPLE_SESSIONS = [
    {"day": 1, "subject": "Python", "minutes": 45},
    {"day": 1, "subject": "Math", "minutes": 30},
    {"day": 2, "subject": "Physics", "minutes": 50},
    {"day": 2, "subject": "Python", "minutes": 40},
    {"day": 3, "subject": "Math", "minutes": 60},
    {"day": 3, "subject": "Physics", "minutes": 25},
    {"day": 4, "subject": "Python", "minutes": 55},
    {"day": 4, "subject": "Math", "minutes": 35},
    {"day": 5, "subject": "Physics", "minutes": 45},
    {"day": 5, "subject": "Python", "minutes": 65},
    {"day": 5, "subject": "Math", "minutes": 40},
    {"day": 1, "subject": "Physics", "minutes": 30},
]


def add_session(sessions: list[dict]) -> None:
    print("\n--- Add Study Session ---")
    while True:
        raw_day = input("Enter day (1=Mon .. 7=Sun): ").strip()
        if raw_day.isdigit() and 1 <= int(raw_day) <= 7:
            day = int(raw_day)
            break
        print("Invalid day. Please enter a whole number from 1 to 7.")

    while True:
        subject = " ".join(input("Enter subject: ").strip().split())
        if subject:
            break
        print("Subject cannot be empty.")

    while True:
        raw_minutes = input("Enter minutes studied (positive whole number): ").strip()
        if raw_minutes.isdigit() and int(raw_minutes) > 0:
            minutes = int(raw_minutes)
            break
        print("Invalid minutes. Please enter a positive whole number (e.g., 45).")

    sessions.append({"day": day, "subject": subject, "minutes": minutes})
    print(f"Added: {day},{subject},{minutes} ({DAY_NAMES[day]} - {subject}: {minutes} mins)")


def view_sessions(sessions: list[dict]) -> None:
    print("\n--- Saved Study Sessions ---")
    if not sessions:
        print("No study sessions recorded yet.")
        return

    print(f"{'#':<4} {'CSV Format':<22} {'Day':<10} {'Subject':<15} {'Minutes':>7}")
    print("-" * 64)
    for idx, s in enumerate(sessions, start=1):
        csv_repr = f"{s['day']},{s['subject']},{s['minutes']}"
        day_label = DAY_NAMES[s["day"]]
        print(f"{idx:<4} {csv_repr:<22} {day_label:<10} {s['subject']:<15} {s['minutes']:>7}")


def show_summary(sessions: list[dict]) -> None:
    print("\n--- Weekly Study Summary ---")
    if not sessions:
        print("No study sessions recorded yet.")
        return

    total_minutes = sum(s["minutes"] for s in sessions)
    hours, rem_minutes = divmod(total_minutes, 60)

    by_subject: dict[str, int] = defaultdict(int)
    by_day: dict[int, int] = defaultdict(int)

    for s in sessions:
        by_subject[s["subject"]] += s["minutes"]
        by_day[s["day"]] += s["minutes"]

    print(f"Total Sessions : {len(sessions)}")
    print(f"Total Time     : {total_minutes} mins ({hours}h {rem_minutes}m)")

    print("\nBy Subject:")
    for subject, mins in sorted(by_subject.items(), key=lambda item: (-item[1], item[0])):
        pct = (mins / total_minutes) * 100
        print(f"  - {subject:<15}: {mins:>4} mins ({pct:5.1f}%)")

    print("\nBy Day (1-7):")
    for day_num in range(1, 8):
        mins = by_day.get(day_num, 0)
        print(f"  - {day_num} ({DAY_NAMES[day_num]:<9}): {mins:>4} mins")


def print_ascii_bar_chart(title: str, labels_and_values: list[tuple[str, int]], max_width: int = 36) -> None:
    print(f"\n{title}")
    print("-" * (max_width + 24))
    max_val = max((val for _, val in labels_and_values), default=0)
    for label, val in labels_and_values:
        bar_len = int((val / max_val) * max_width) if max_val > 0 else 0
        bar = "#" * bar_len
        print(f"{label:<14} | {bar:<{max_width}} {val}m")


def display_charts(sessions: list[dict]) -> None:
    print("\n--- Study Charts ---")
    if not sessions:
        print("No study sessions recorded yet.")
        return

    by_subject: dict[str, int] = defaultdict(int)
    by_day: dict[int, int] = defaultdict(int)
    for s in sessions:
        by_subject[s["subject"]] += s["minutes"]
        by_day[s["day"]] += s["minutes"]

    subject_items = sorted(by_subject.items(), key=lambda item: (-item[1], item[0]))
    day_items = [(f"{d} {DAY_NAMES[d][:3]}", by_day.get(d, 0)) for d in range(1, 8)]

    print_ascii_bar_chart("Minutes by Subject", subject_items)
    print_ascii_bar_chart("Minutes by Day", day_items)

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nTip: Install 'matplotlib' (`pip install matplotlib`) to also open graphical charts.")
        return

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    ax1.bar([item[0] for item in subject_items], [item[1] for item in subject_items])
    ax1.set_title("Study Time by Subject")
    ax1.set_xlabel("Subject")
    ax1.set_ylabel("Minutes")

    ax2.bar([item[0] for item in day_items], [item[1] for item in day_items])
    ax2.set_title("Study Time by Day (1–7)")
    ax2.set_xlabel("Day")
    ax2.set_ylabel("Minutes")

    plt.tight_layout()
    plt.show()


def print_menu() -> None:
    print("\n===============================")
    print("   Weekly Study Time Tracker")
    print("===============================")
    print("1. Add a session")
    print("2. View saved sessions")
    print("3. Show summary")
    print("4. Display charts")
    print("5. Exit")


def main() -> None:
    sessions = [dict(item) for item in SAMPLE_SESSIONS]

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_session(sessions)
        elif choice == "2":
            view_sessions(sessions)
        elif choice == "3":
            show_summary(sessions)
        elif choice == "4":
            display_charts(sessions)
        elif choice == "5":
            print("Exiting Study Time Tracker. Good luck with your studies!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
