"""Quiz Game.

Run the game:   python quiz.py
Run the tests:  python -m unittest -v test_quiz
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).parent
QUESTIONS_FILE = HERE / "questions.json"
HIGH_SCORE_FILE = HERE / "high_score.txt"


def load_questions(path=QUESTIONS_FILE):
    """Reads the questions file and returns the list. Raises ValueError with a clear message if a question
    has fewer than 2 options or its answer is not one of its options."""
    questions = json.loads(Path(path).read_text(encoding="utf-8"))
    for i, q in enumerate(questions, start=1):
        options = q.get("options", [])
        if len(options) < 2:
            raise ValueError(f"Question {i} has fewer than 2 options.")
        if q.get("answer") not in options:
            raise ValueError(f"Question {i} answer is not in its options.")
    return questions


def check_answer(question, choice):
    """choice is the option number the player typed, from 1. Returns True if that option is the answer."""
    options = question["options"]
    if not (1 <= choice <= len(options)):
        return False
    return options[choice - 1] == question["answer"]


def percentage(correct, total):
    """The score as a whole-number percentage, rounded: 7 out of 9 -> 78."""
    if total == 0:
        return 0
    return round((correct / total) * 100)


def load_high_score(path=HIGH_SCORE_FILE):
    """The saved high score, or 0 if the file is missing or does not hold a number."""
    try:
        return int(Path(path).read_text(encoding="utf-8").strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score, path=HIGH_SCORE_FILE):
    Path(path).write_text(str(score), encoding="utf-8")


def ask_choice(count):
    """Asks until the player types a number from 1 to count, and returns it."""
    while True:
        raw = input("Your answer: ").strip()
        try:
            choice = int(raw)
        except ValueError:
            print(f"Please enter a number from 1 to {count}.")
            continue
        if 1 <= choice <= count:
            return choice
        print(f"Please enter a number from 1 to {count}.")


def run_quiz(questions):
    """Asks every question in a random order and returns the number of correct answers."""
    questions = list(questions)
    random.shuffle(questions)
    correct = 0
    for i, q in enumerate(questions, start=1):
        print(f"\nQ{i}. {q['question']}")
        options = q["options"]
        for num, opt in enumerate(options, start=1):
            print(f"  {num}. {opt}")
        choice = ask_choice(len(options))
        if check_answer(q, choice):
            print("Correct!")
            correct += 1
        else:
            print(f"Wrong! The right answer was: {q['answer']}")
    return correct


def main():
    questions = load_questions()
    high_score = load_high_score()
    total = len(questions)

    print("Welcome to the Quiz Game!")
    print(f"High score: {high_score}/{total}")

    score = run_quiz(questions)
    pct = percentage(score, total)
    print(f"\nFinal score: {score}/{total} ({pct}%)")

    if pct >= 80:
        print("Great job!")
    elif pct >= 50:
        print("Good effort!")
    else:
        print("Keep practicing!")

    if score > high_score:
        save_high_score(score)
        print(f"New high score: {score}/{total}!")


if __name__ == "__main__":
    main()
