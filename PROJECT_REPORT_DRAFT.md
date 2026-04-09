# PROJECT REPORT

## 1. Title

**AI-Based Smart Study Assistant for Personalized Learning and Productivity**

## 2. Index

1. Title  
2. Index  
3. Problem Statement  
4. Introduction  
5. Literature Review  
6. Bill of Materials / Software Used  
7. Implementation  
8. Proof of Concept  
9. References  

## 3. Problem Statement

Students often find it difficult to manage their study schedule, identify weak subjects, and revise in a structured way. Most students either depend on manual timetables or use generic productivity tools that do not adapt to their learning needs.

This project proposes an **AI-Based Smart Study Assistant** developed as a software project using concepts from **Python**, **AI/NLP**, and **data structures**. The system helps students:

- create a personalized study plan
- generate topic-based quiz questions
- track quiz performance
- get revision suggestions based on weak areas

The goal is to provide a simple and practical academic assistant that improves learning productivity using software intelligence.

## 4. Introduction

With increasing academic pressure, students need tools that can support planning, revision, and self-assessment. Traditional planners are static and do not provide intelligent feedback. A software-based smart assistant can solve this problem by combining subject priority, quiz generation, and performance tracking in one system.

This project is implemented in Python and works as a command-line application. It demonstrates the application of:

- **Python programming** for logic implementation
- **AI/NLP concept inspiration** for intelligent quiz-based learning support
- **data structures** such as lists, dictionaries, and JSON-based storage

The assistant accepts study subjects from the user, creates a weekly schedule based on subject weakness, conducts quizzes from a structured question bank, stores performance data, and suggests which topics require more revision.

## 5. Literature Review

Several existing tools inspired this project:

- **Quizlet** provides quizzes and flashcards, but it does not generate a personalized weekly study schedule.
- **Google Calendar** helps with scheduling, but it does not track academic quiz performance or revision needs.
- **Notion AI** improves productivity, but it is not focused specifically on student learning analytics and adaptive revision.

Limitations observed in existing tools:

- lack of student-specific adaptive scheduling
- no simple integrated study planner and quiz system in one lightweight tool
- limited focus on revision suggestions based on performance

The proposed system improves on these points by integrating planning, quiz practice, and progress tracking into one compact Python project.

## 6. Bill of Materials / Software Used

### Software

- Python 3
- Visual Studio Code
- GitHub for version control

### Python Libraries Used

- `random` for quiz question selection
- `json` for data storage
- `os` for file handling
- `unittest` for basic testing

### Files Used in the Project

- `main_cli.py`
- `study_planner.py`
- `quiz_generator.py`
- `progress_tracker.py`
- `data_store.py`
- `questions.json`
- `schedule.json`
- `progress.json`

### Hardware

- Laptop / PC

No special electronic hardware is required because this is a software project.

## 7. Implementation

The project is divided into four main modules.

### 7.1 User Input and Main Control Module

The main program is implemented in `main_cli.py`. It displays a menu-driven interface through which the user can:

- create a personalized study plan
- take a quiz
- view the generated schedule
- view progress tracking details

This file acts as the controller of the whole project and connects all other modules together.

### 7.2 Study Planner Module

The study planner is implemented in `study_planner.py`.

Working:

- the user enters subject names
- for each subject, the user assigns a weakness level from 1 to 5
- weaker subjects receive higher priority
- the system generates a weekly schedule for morning, afternoon, and evening slots
- the final timetable is stored in `schedule.json`

This module uses lists and dictionaries to create a structured weekly study plan.

### 7.3 Quiz Generator Module

The quiz generator is implemented in `quiz_generator.py`.

Working:

- quiz questions are stored in `questions.json`
- the user selects a topic
- the system selects questions randomly
- multiple-choice questions are displayed
- the user enters the answer
- the system checks whether the answer is correct and calculates the score

This module demonstrates the use of Python logic, condition checking, and randomization.

### 7.4 Progress Tracker Module

The progress tracker is implemented in `progress_tracker.py`.

Working:

- after each quiz, the score is stored in `progress.json`
- the total correct answers, total questions, and number of attempts are recorded
- the system calculates accuracy percentage
- topics with low accuracy are shown as revision suggestions

This makes the project more intelligent and useful for students because it provides feedback instead of only showing raw scores.

### 7.5 Data Storage Module

The data storage logic is implemented in `data_store.py`.

Working:

- JSON files are used to store project data
- `schedule.json` stores the weekly timetable
- `questions.json` stores quiz questions
- `progress.json` stores student quiz performance

This approach keeps the project simple, readable, and easy to maintain.

### 7.6 Algorithm

The basic working algorithm of the system is:

1. Take subject names and priority levels from the user.
2. Generate a personalized weekly study schedule.
3. Load quiz questions from the question bank.
4. Conduct the quiz for the selected topic.
5. Calculate score and update progress.
6. Display progress and revision suggestions.

### 7.7 Sample Code Snippet

```python
def update_progress(topic, score, total):
    progress = load_json(PROGRESS_FILE, default={})

    if topic not in progress:
        progress[topic] = {"correct": 0, "total": 0, "attempts": 0}

    progress[topic]["correct"] += score
    progress[topic]["total"] += total
    progress[topic]["attempts"] += 1

    save_json(PROGRESS_FILE, progress)
```

The above code stores quiz results and updates progress after every quiz attempt.

## 8. Proof of Concept

Since this is a software project, proof of concept is demonstrated using terminal outputs.

The following screenshots should be attached in the report:

### Screenshot 1: Main Menu

Show the program running and displaying the menu options.

### Screenshot 2: Personalized Study Plan Creation

Show:

- entering subject names
- entering weakness levels
- generated weekly study schedule

### Screenshot 3: Quiz Generation and User Answers

Show:

- topic selection
- generated quiz questions
- user entering answers
- final score display

### Screenshot 4: Progress Tracking Output

Show:

- cumulative score
- accuracy percentage
- smart revision suggestion for weak topics

These screenshots prove that the project was implemented and executed successfully.

## 9. References

1. Python Documentation: https://docs.python.org/3/
2. `json` module documentation: https://docs.python.org/3/library/json.html
3. `random` module documentation: https://docs.python.org/3/library/random.html
4. `unittest` documentation: https://docs.python.org/3/library/unittest.html
5. Quizlet: https://quizlet.com/
6. Google Calendar: https://calendar.google.com/
7. Notion AI: https://www.notion.so/product/ai
