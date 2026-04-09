from data_store import load_json, save_json


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
TIME_SLOTS = ["Morning", "Afternoon", "Evening"]
SCHEDULE_FILE = "schedule.json"


def collect_subjects():
    """Ask the user for subjects and their priority."""
    subjects = []
    print("\nEnter your study subjects.")
    print("Type 'done' when you finish adding subjects.\n")

    while True:
        name = input("Subject name: ").strip()
        if not name:
            print("Please enter a subject name.")
            continue
        if name.lower() == "done":
            break

        weakness = input("Weakness level for this subject (1 = strong, 5 = weak): ").strip()
        try:
            weakness = int(weakness)
        except ValueError:
            weakness = 3

        weakness = max(1, min(5, weakness))
        subjects.append({"name": name.title(), "weakness": weakness})
        print(f"Added {name.title()} with priority level {weakness}.\n")

    return subjects


def create_personalized_schedule(subjects):
    """Create a weekly schedule that favors weaker subjects."""
    if not subjects:
        return {}

    ordered_subjects = sorted(subjects, key=lambda item: item["weakness"], reverse=True)
    weighted_subjects = []

    for subject in ordered_subjects:
        weighted_subjects.extend([subject["name"]] * subject["weakness"])

    schedule = {}
    pointer = 0

    for day in DAYS:
        schedule[day] = {}
        for slot in TIME_SLOTS:
            subject_name = weighted_subjects[pointer % len(weighted_subjects)]
            schedule[day][slot] = subject_name
            pointer += 1

    save_json(SCHEDULE_FILE, schedule)
    return schedule


def display_schedule(schedule=None):
    """Display the saved or provided weekly schedule."""
    if schedule is None:
        schedule = load_json(SCHEDULE_FILE, default={})

    if not schedule:
        print("\nNo study schedule found. Please create one first.\n")
        return

    print("\nGenerated Weekly Study Schedule")
    print("-" * 40)
    for day in DAYS:
        slots = schedule.get(day, {})
        print(
            f"{day:<10} | "
            f"Morning: {slots.get('Morning', '-')} | "
            f"Afternoon: {slots.get('Afternoon', '-')} | "
            f"Evening: {slots.get('Evening', '-')}"
        )
    print("-" * 40)


def run_planner():
    """Interactive planner flow."""
    subjects = collect_subjects()
    if not subjects:
        print("\nNo subjects were added, so no schedule was created.\n")
        return {}

    schedule = create_personalized_schedule(subjects)
    print("\nPersonalized study schedule created successfully.")
    display_schedule(schedule)
    return schedule
