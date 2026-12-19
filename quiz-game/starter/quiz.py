"""Quiz Game (starter). Complete every TODO, then delete the TODO comments.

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
    # TODO: check every question as described above
    return questions


def check_answer(question, choice):
    """choice is the option number the player typed, from 1. Returns True if that option is the answer."""
    # TODO
    raise NotImplementedError("check_answer")


def percentage(correct, total):
    """The score as a whole-number percentage, rounded: 7 out of 9 -> 78."""
    # TODO
    raise NotImplementedError("percentage")


def load_high_score(path=HIGH_SCORE_FILE):
    """The saved high score, or 0 if the file is missing or does not hold a number."""
    # TODO: see high_score_notes.md
    raise NotImplementedError("load_high_score")


def save_high_score(score, path=HIGH_SCORE_FILE):
    # TODO
    raise NotImplementedError("save_high_score")


def ask_choice(count):
    """Asks until the player types a number from 1 to count, and returns it."""
    # TODO: input("Your answer: "), int() in try / except, check the range, ask again if needed
    raise NotImplementedError("ask_choice")


def run_quiz(questions):
    """Asks every question in a random order and returns the number of correct answers."""
    questions = list(questions)
    random.shuffle(questions)
    correct = 0
    # TODO: for each question: print it with numbered options (1., 2., ...), get ask_choice(),
    #       say "Correct!" or show the right answer, and count the correct ones
    return correct


def main():
    # TODO: show the high score, run the quiz, print the score, percentage() and a short message,
    #       and save a new high score if it was beaten
    raise NotImplementedError("main")


if __name__ == "__main__":
    main()
