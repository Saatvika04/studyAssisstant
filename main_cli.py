from progress_tracker import display_progress, update_progress
from quiz_generator import conduct_quiz, load_questions
from study_planner import display_schedule, run_planner


def print_header():
    print("\n" + "=" * 48)
    print("AI-BASED SMART STUDY ASSISTANT")
    print("=" * 48)
    print("1. Create Personalized Study Plan")
    print("2. Generate and Take Quiz")
    print("3. View Study Schedule")
    print("4. View Progress Tracking")
    print("5. Exit")


def main():
    questions = load_questions()

    while True:
        print_header()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            run_planner()
        elif choice == "2":
            result = conduct_quiz(questions)
            if result:
                update_progress(result["topic"], result["score"], result["total"])
        elif choice == "3":
            display_schedule()
        elif choice == "4":
            display_progress()
        elif choice == "5":
            print("\nThank you for using the Smart Study Assistant.")
            break
        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
