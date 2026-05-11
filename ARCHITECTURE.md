# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- `quiz/data.py`: Data models and question bank management
  - Question class (id, text, type, options, correct_answer)
  - QuestionBank class (load from file, filter by topic, get_random)
  
- `quiz/quiz.py`: Core quiz logic
  - QuizSession class (track score, current question, progress)
  - Methods: start(), answer(), next(), finish(), get_score()
  
- `quiz/ui.py`: User interface
  - display_question(question), get_user_answer(), display_results()
  - Handle both multiple-choice and short-answer input
  
- `quiz/main.py`: Entry point
  - Parse CLI arguments (--config, --show-answers)
  - Wire modules together, run quiz loop

## Interfaces

### quiz.data
- `Question(id: int, text: str, qtype: str, options: List[str], answer: str)`
- `QuestionBank.load(filepath: str) -> List[Question]`
- `QuestionBank.get_by_topic(topic: str) -> List[Question]`
- `QuestionBank.get_random(count: int) -> List[Question]`

### quiz.quiz
- `QuizSession(questions: List[Question])`
- Methods:
  - `start() -> None`: Initialize session
  - `answer(user_input: str) -> bool`: Submit answer, return correctness
  - `next() -> bool`: Move to next question, return False if done
  - `finish() -> Dict`: End session, return summary {total, correct, answers}
  - `get_score() -> int`: Return current score
  - `current_question() -> Question | None`

### quiz.ui
- `display_question(q: Question) -> None`: Show question and options
- `get_user_answer(qtype: str) -> str`: Get input, validate, return answer
- `display_results(summary: Dict, show_answers: bool) -> None`: Show score and optionally correct answers

### quiz.main
- CLI args: `--config FILE`, `--show-answers`, `--topic TOPIC`
- Return exit code (0 success, 1 error)

## Shared Data Structures

```python
Question = {
    "id": int,
    "text": str,
    "qtype": "multiple_choice" | "short_answer",
    "options": List[str],  # None for short_answer
    "answer": str
}

QuizSummary = {
    "total": int,
    "correct": int,
    "answers": List[Dict]  # {question, user_answer, correct, is_correct}
}
```

## External Dependencies

- Standard library only (no external dependencies)
- Uses: `json` for config loading, `argparse` for CLI, `random` for question selection
