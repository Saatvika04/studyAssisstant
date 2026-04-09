from data_store import load_json, save_json


PROGRESS_FILE = "progress.json"


def update_progress(topic, score, total):
    """Update cumulative progress for a topic."""
    progress = load_json(PROGRESS_FILE, default={})

    if topic not in progress:
        progress[topic] = {"correct": 0, "total": 0, "attempts": 0}

    progress[topic]["correct"] += score
    progress[topic]["total"] += total
    progress[topic]["attempts"] += 1

    save_json(PROGRESS_FILE, progress)
    return progress[topic]


def get_revision_suggestions(progress=None):
    """Return weak topics that need more revision."""
    if progress is None:
        progress = load_json(PROGRESS_FILE, default={})

    suggestions = []
    for topic, stats in progress.items():
        total = stats.get("total", 0)
        correct = stats.get("correct", 0)
        percentage = (correct / total * 100) if total else 0
        if percentage < 60:
            suggestions.append((topic, percentage))

    suggestions.sort(key=lambda item: item[1])
    return suggestions


def display_progress():
    """Print progress details and revision suggestions."""
    progress = load_json(PROGRESS_FILE, default={})
    if not progress:
        print("\nNo progress data available yet.\n")
        return

    print("\nProgress Tracking Dashboard")
    print("-" * 40)
    for topic, stats in sorted(progress.items()):
        correct = stats.get("correct", 0)
        total = stats.get("total", 0)
        attempts = stats.get("attempts", 0)
        percentage = (correct / total * 100) if total else 0
        print(
            f"{topic:<12} | Score: {correct}/{total} | "
            f"Accuracy: {percentage:>5.1f}% | Attempts: {attempts}"
        )

    suggestions = get_revision_suggestions(progress)
    print("-" * 40)
    if suggestions:
        print("Smart Revision Suggestions:")
        for topic, percentage in suggestions:
            print(f"- Focus more on {topic} ({percentage:.1f}% accuracy)")
    else:
        print("Great work! No urgent revision topics right now.")
    print("-" * 40)
