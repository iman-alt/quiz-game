# Text-Based Quiz Game

A command-line quiz game that loads questions from a JSON file, tracks your score, and times your answers.

## Features

- Loads questions from any JSON file
- Multiple choice with 4 options per question
- Tracks time taken per answer
- Shows final score with percentage and feedback
- Easy to add new quiz topics by creating new JSON files

## Usage

```bash
python quiz.py
```

Select a quiz file from the menu and answer each question by typing 1, 2, 3, or 4.

## Adding Your Own Questions

Create a new `.json` file in the same folder with this format:

```json
[
  {
    "question": "Your question here?",
    "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
    "answer": 1
  }
]
```

The `answer` field is the number of the correct option (1-4).

## Tech

- Python 3
- JSON for question storage
- `time` module for answer timing