from typing import Dict, List
from quiz.data import Question


def display_question(q: Question) -> None:
    print(f"\n{q.text}")
    if q.options:
        for i, option in enumerate(q.options):
            print(f"  {i + 1}. {option}")


def get_user_answer(qtype: str) -> str:
    while True:
        if qtype == "multiple_choice":
            answer = input("Enter your choice (number): ").strip()
            if answer.isdigit():
                return answer
            print("Please enter a valid number.")
        else:
            return input("Enter your answer: ").strip()


def display_results(summary: Dict, show_answers: bool) -> None:
    print("\n" + "=" * 40)
    print("QUIZ RESULTS")
    print("=" * 40)
    print(f"Score: {summary['correct']}/{summary['total']}")
    print(f"Percentage: {summary['correct'] / summary['total'] * 100:.1f}%")
    
    if show_answers:
        print("\n" + "-" * 40)
        print("CORRECT ANSWERS")
        print("-" * 40)
        for entry in summary["answers"]:
            status = "✓" if entry["is_correct"] else "✗"
            print(f"{status} {entry['question']}")
            print(f"  Your answer: {entry['user_answer']}")
            if not entry["is_correct"]:
                print(f"  Correct answer: {entry['correct']}")
