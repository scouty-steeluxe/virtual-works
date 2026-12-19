import json
import os
import random

base_dir = os.path.dirname(os.path.abspath(__file__))
questions_file = os.path.join(base_dir, "questions.json")
high_score_file = os.path.join(base_dir, "high_score.txt")


def load_high_score():
    if not os.path.exists(high_score_file):
        return 0
    try:
        with open(high_score_file, "r") as f:
            return int(f.read().strip())
    except ValueError:
        return 0


def save_high_score(score):
    with open(high_score_file, "w") as f:
        f.write(str(score))


def load_questions():
    with open(questions_file, "r") as f:
        return json.load(f)


def run_quiz():
    questions = load_questions()
    high_score = load_high_score()

    print("Welcome to the Quiz Game!")
    print(f"Current High Score: {high_score}/{len(questions)}\n")

    random.shuffle(questions)
    score = 0

    for i, q in enumerate(questions, start=1):
        print(f"Q{i}. {q['question']}")
        options = q["options"]
        for num, option in enumerate(options, start=1):
            print(f"  {num}. {option}")

        while True:
            pick = input(f"Your answer (1-{len(options)}): ").strip()
            if pick.isdigit() and 1 <= int(pick) <= len(options):
                chosen = options[int(pick) - 1]
                break
            print(f"Please enter a number from 1 to {len(options)}.")

        if chosen == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {q['answer']}\n")

    total = len(questions)
    percent = (score / total) * 100

    print("--- Quiz Finished ---")
    print(f"Your Score: {score}/{total} ({percent:.1f}%)")

    if percent >= 80:
        print("Awesome job!")
    elif percent >= 50:
        print("Not bad, keep practicing!")
    else:
        print("Better luck next time!")

    if score > high_score:
        save_high_score(score)
        print(f"New High Score: {score}/{total}!")


run_quiz()
