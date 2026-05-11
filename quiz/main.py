import argparse
import sys
from quiz.data import QuestionBank
from quiz.quiz import QuizSession
from quiz.ui import display_question, get_user_answer, display_results


def main() -> int:
    parser = argparse.ArgumentParser(description="Quiz Tracker Application")
    parser.add_argument("--config", required=True, help="Path to config file")
    parser.add_argument("--show-answers", action="store_true", help="Show correct answers after quiz")
    parser.add_argument("--topic", default=None, help="Filter questions by topic")
    
    args = parser.parse_args()
    
    try:
        question_bank = QuestionBank()
        question_bank.load(args.config)
        
        if args.topic:
            questions = question_bank.get_by_topic(args.topic)
        else:
            questions = question_bank.get_random(10)
        
        if not questions:
            print("No questions found.")
            return 1
        
        session = QuizSession(questions)
        session.start()
        
        for _ in range(len(questions)):
            q = session.current_question()
            if not q:
                break
            
            display_question(q)
            answer = get_user_answer(q.qtype)
            session.answer(answer)
            
            if not session.next():
                break
        
        summary = session.finish()
        display_results(summary, args.show_answers)
        
        return 0
        
    except FileNotFoundError:
        print(f"Error: Config file not found: {args.config}")
        return 1
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
