import random

from data_store import load_json


QUESTIONS_FILE = "questions.json"


def load_questions(file_path=QUESTIONS_FILE):
    """Load the question bank from JSON."""
    return load_json(file_path, default={})


def list_topics(questions):
    """Return available topic names."""
    return sorted(questions.keys())


def get_quiz_questions(topic, questions, total_questions):
    """Return a shuffled list of questions for the chosen topic."""
    topic_questions = questions.get(topic, [])
    if not topic_questions:
        return []

    shuffled = topic_questions[:]
    random.shuffle(shuffled)
    return shuffled[: min(total_questions, len(shuffled))]


def ask_question(question_data, number):
    """Ask one MCQ question and return 1 if correct else 0."""
    print(f"\nQ{number}. {question_data['question']}")
    options = question_data["options"]
    labels = ["A", "B", "C", "D"]

    for label, option in zip(labels, options):
        print(f"  {label}. {option}")

    answer = input("Your answer (A/B/C/D): ").strip().upper()
    correct = question_data["answer"].strip().upper()

    if answer == correct:
        print("Correct!")
        return 1

    correct_index = labels.index(correct)
    print(f"Wrong! Correct answer: {correct}. {options[correct_index]}")
    return 0


def conduct_quiz(questions):
    """Run an interactive quiz and return result details."""
    topics = list_topics(questions)
    if not topics:
        print("\nNo questions are available right now.\n")
        return None

    print("\nAvailable topics:")
    for topic in topics:
        print(f"- {topic}")

    topic = input("\nChoose a topic: ").strip().title()
    if topic not in questions:
        print("Invalid topic selected.")
        return None

    total_questions = input("How many questions do you want? ").strip()
    try:
        total_questions = int(total_questions)
    except ValueError:
        print("Please enter a valid number.")
        return None

    selected_questions = get_quiz_questions(topic, questions, total_questions)
    if not selected_questions:
        print("No questions found for that topic.")
        return None

    score = 0
    for number, question_data in enumerate(selected_questions, start=1):
        score += ask_question(question_data, number)

    print("\nQuiz Completed")
    print("-" * 20)
    print(f"Topic: {topic}")
    print(f"Score: {score}/{len(selected_questions)}")
    print("-" * 20)

    return {
        "topic": topic,
        "score": score,
        "total": len(selected_questions),
    }
