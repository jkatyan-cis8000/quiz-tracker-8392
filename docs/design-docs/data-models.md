# Data Models and Question Bank

## Overview

The `quiz.data` module provides the core data structures for the quiz tracker application. It defines the `Question` class for representing individual quiz questions and the `QuestionBank` class for managing collections of questions.

## Architecture

```
quiz/
├── data.py      # Data models and question bank
└── __init__.py  # Package marker
```

## Question Class

Represents a single quiz question with all its metadata.

### Fields

- `id` (int): Unique identifier for the question
- `text` (str): The question text displayed to users
- `qtype` (str): Question type, either `"multiple_choice"` or `"short_answer"`
- `options` (List[str]): List of answer options (empty for short_answer)
- `answer` (str): The correct answer string
- `topic` (str): Optional topic tag for filtering

### Constructor

```python
Question(id: int, text: str, qtype: str, options: List[str], answer: str)
```

## QuestionBank Class

Manages a collection of questions with support for loading from JSON, filtering by topic, and random selection.

### Methods

#### `load(filepath: str) -> List[Question]`

Loads questions from a JSON file.

**JSON Format:**
```json
{
  "questions": [
    {
      "id": 1,
      "text": "What is 2+2?",
      "qtype": "multiple_choice",
      "options": ["3", "4", "5"],
      "answer": "4",
      "topic": "math"
    }
  ]
}
```

**Parameters:**
- `filepath`: Path to the JSON file

**Returns:**
- List of Question objects

#### `get_by_topic(topic: str) -> List[Question]`

Filters questions by topic.

**Parameters:**
- `topic`: Topic string to filter by

**Returns:**
- List of questions matching the topic

#### `get_random(count: int) -> List[Question]`

Returns random questions from the bank.

**Parameters:**
- `count`: Number of questions to return

**Returns:**
- List of random questions (all questions if count >= total)

## Implementation Notes

### JSON Schema

Questions are stored as a list of objects with required fields (`id`, `text`, `qtype`, `answer`) and optional `options` and `topic` fields. The `options` field defaults to an empty list for short_answer questions.

### Topic Filtering

Topics are optional metadata attached to questions. Questions without a topic are assigned an empty string and will only match the empty string topic filter.

### Random Selection

The `get_random` method uses `random.sample` for unbiased selection. If the requested count exceeds available questions, all questions are returned.

## Usage Example

```python
from quiz.data import QuestionBank

bank = QuestionBank()
questions = bank.load("questions.json")

math_questions = bank.get_by_topic("math")
random_questions = bank.get_random(5)
```

## Future Extensibility

Potential enhancements:
- Question validation on load
- Topic hierarchy or tagging
- Weighted random selection
- Question metadata (difficulty, tags)
