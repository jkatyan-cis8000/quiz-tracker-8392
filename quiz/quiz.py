from typing import List, Dict, Optional


class QuizSession:
    def __init__(self, questions: List):
        self.questions = questions
        self.current_index = 0
        self.score = 0
        self.answers: List[Dict] = []

    def start(self) -> None:
        self.current_index = 0
        self.score = 0
        self.answers = []

    def answer(self, user_input: str) -> bool:
        if self.current_index >= len(self.questions):
            return False
        question = self.questions[self.current_index]
        is_correct = user_input.strip().lower() == question.answer.strip().lower()
        if is_correct:
            self.score += 1
        self.answers.append({
            "question": question.text,
            "user_answer": user_input,
            "correct": question.answer,
            "is_correct": is_correct
        })
        return is_correct

    def next(self) -> bool:
        self.current_index += 1
        return self.current_index < len(self.questions)

    def finish(self) -> Dict:
        return {
            "total": len(self.questions),
            "correct": self.score,
            "answers": self.answers
        }

    def get_score(self) -> int:
        return self.score

    def current_question(self) -> Optional:
        if self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None
