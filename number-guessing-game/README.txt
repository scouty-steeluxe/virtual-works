VirtualWorks Game Development internship
Task 1: Number Guessing Game
============================================================

A starter with the game split into testable functions, a test file, a test table, a guide to
fair attempt limits and a README template.

WHAT IS INSIDE
--------------
- README_template.md
    A README to fill: how to run it, the levels, and a sample game.
- fair_attempts.md
    How many guesses the best strategy needs for each range (halving), and how to choose
    fair attempt limits.
- starter/
    guess.py: the game split into get_hint(), parse_guess(), play() and main(), with a
    LEVELS table to fill. Each TODO says what to write.
- test_guess.py
    Tests for your functions: every hint, 17 typed inputs (letters, empty, decimals, out of
    range), the levels, a full game and running out of attempts.
- test_table.md
    The same checks as a table you can try by hand, plus what to paste as a sample game.

HOW TO USE THESE FILES
----------------------
1. Copy starter/guess.py and test_guess.py into your repository folder.
2. Complete the TODOs in guess.py, one function at a time.
3. Run the tests from the folder that holds your game file and the test file: python -m
   unittest -v (all tests should pass).
4. Play a few games, then paste one into README.md as the sample game.

GOOD TO KNOW
------------
- The tests use the function names in the starter. If you rename one, change the test file
  too.
- Using another language? Use test_table.md as your test list.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
