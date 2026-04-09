# Demo Guide

## How to Run

Open the terminal in the project folder and run:

```powershell
python main_cli.py
```

## Screenshot Flow

Take screenshots in this order for the report.

### 1. Main Menu

Run the program and capture the first screen showing:

- project title
- menu options 1 to 5

### 2. Study Planner Output

Choose option `1` and enter sample values like:

```text
Python
5
Artificial Intelligence
4
Data Structures
3
done
```

This will generate a weekly schedule. Take one screenshot showing:

- subject entry
- generated timetable

### 3. Quiz Output

Choose option `2` and use:

```text
Python
2
```

Answer the questions. Take one screenshot showing:

- available topics
- one or two quiz questions
- answer input
- final score

### 4. Progress Tracking Output

Choose option `4`.

Take one screenshot showing:

- topic score
- accuracy percentage
- revision suggestion

## Suggested Demo Order

Use this sequence during your final run:

```text
1
Python
5
Artificial Intelligence
4
Data Structures
3
done
2
Python
2
B
C
4
5
```

## Files You Can Mention in Implementation

- `main_cli.py`
- `study_planner.py`
- `quiz_generator.py`
- `progress_tracker.py`
- `data_store.py`
- `questions.json`

## If Python Does Not Run

Install Python 3 and make sure `python` works in the VS Code terminal.
