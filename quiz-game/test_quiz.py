"""Tests for quiz.py (Quiz Game). Put this file next to quiz.py and questions.json and run:
    python -m unittest -v test_quiz"""
import builtins
import contextlib
import io
import json
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import quiz

THREE = [{"question": "Q1", "options": ["right", "wrong", "wrong 2", "wrong 3"], "answer": "right"},
         {"question": "Q2", "options": ["yes", "no"], "answer": "yes"},
         {"question": "Q3", "options": ["cat", "dog", "lion"], "answer": "cat"}]


class TestQuestions(unittest.TestCase):
    def test_questions_file_loads(self):
        qs = quiz.load_questions()
        self.assertGreaterEqual(len(qs), 10, "store at least 10 questions")
        for q in qs:
            self.assertIn(q["answer"], q["options"], q["question"])

    def test_broken_question_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "q.json"
            p.write_text(json.dumps([{"question": "2 + 2?", "options": ["3", "5"], "answer": "4"}]), encoding="utf-8")
            with self.assertRaises(ValueError):
                quiz.load_questions(p)


class TestScoring(unittest.TestCase):
    def test_check_answer(self):
        q = {"question": "?", "options": ["A", "B", "C", "D"], "answer": "C"}
        self.assertTrue(quiz.check_answer(q, 3))
        for wrong in (1, 2, 4):
            self.assertFalse(quiz.check_answer(q, wrong))

    def test_percentage(self):
        for correct, total, want in [(7, 9, 78), (10, 10, 100), (0, 10, 0), (2, 3, 67), (1, 3, 33)]:
            with self.subTest(correct=correct, total=total):
                self.assertEqual(quiz.percentage(correct, total), want)


class TestHighScore(unittest.TestCase):
    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "high_score.txt"
            self.assertEqual(quiz.load_high_score(p), 0, "no file yet means 0")
            quiz.save_high_score(7, p)
            self.assertEqual(quiz.load_high_score(p), 7)
            p.write_text("not a number", encoding="utf-8")
            self.assertEqual(quiz.load_high_score(p), 0, "a broken file must not crash the game")


class TestQuizLoop(unittest.TestCase):
    def test_counts_correct_answers_and_asks_again_on_bad_input(self):
        answers = ["x", "1", "9", "1", "2"]   # Q1: x (ask again), 1 right; Q2: 9 (ask again), 1 right; Q3: 2 wrong

        def fake_input(prompt=""):
            if not answers:
                raise AssertionError("the quiz asked for more input than expected")
            return answers.pop(0)

        out = io.StringIO()
        with mock.patch.object(builtins, "input", fake_input), mock.patch.object(random, "shuffle", lambda seq: None), \
                mock.patch.object(random, "sample", lambda seq, k: list(seq)[:k]), contextlib.redirect_stdout(out):
            correct = quiz.run_quiz(THREE)
        self.assertEqual(correct, 2)
        self.assertEqual(answers, [], "every typed answer should have been used")


if __name__ == "__main__":
    unittest.main(verbosity=2)
