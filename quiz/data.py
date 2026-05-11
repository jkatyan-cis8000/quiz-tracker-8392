import json
import random
from typing import List


class Question:
    def __init__(self, id: int, text: str, qtype: str, options: List[str], answer: str):
        self.id = id
        self.text = text
        self.qtype = qtype
        self.options = options
        self.answer = answer
        self.topic: str = ""


class QuestionBank:
    def __init__(self):
        self.questions: List[Question] = []
        self._filepath: str = ""

    def load(self, filepath: str) -> List[Question]:
        self._filepath = filepath
        with open(filepath, "r") as f:
            data = json.load(f)
        self.questions = [
            Question(
                id=q["id"],
                text=q["text"],
                qtype=q["qtype"],
                options=q.get("options", []),
                answer=q["answer"],
            )
            for q in data["questions"]
        ]
        for q, raw in zip(self.questions, data["questions"]):
            q.topic = raw.get("topic", "")
        return self.questions

    def get_by_topic(self, topic: str) -> List[Question]:
        return [q for q in self.questions if q.topic == topic]

    def get_random(self, count: int) -> List[Question]:
        if count >= len(self.questions):
            return self.questions.copy()
        return random.sample(self.questions, count)
