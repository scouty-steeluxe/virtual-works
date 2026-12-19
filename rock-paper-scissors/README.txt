VirtualWorks Game Development internship
Task 2: Rock Paper Scissors Game
============================================================

A starter, a test file, the rules table and a README template.

WHAT IS INSIDE
--------------
- README_template.md
    A README to fill, with a sample game.
- rules_table.md
    The 9 results, what "best of 5" means here, and a rules dictionary for a DIFFERENT game
    (water, fire, grass).
- starter/
    rps.py: normalize(), computer_move(), decide() with a BEATS table, play_match() for best
    of 5, and main() with a rematch.
- test_rps.py
    Tests for all 9 combinations, 14 typed inputs, the BEATS table, the fairness of the
    computer (6000 moves) and the best-of-5 score.

HOW TO USE THESE FILES
----------------------
1. Copy starter/rps.py and test_rps.py into your repository folder.
2. Complete the TODOs in rps.py.
3. Run the tests from the folder that holds your game file and the test file: python -m
   unittest -v.
4. Play a match and paste it into README.md.

GOOD TO KNOW
------------
- Best of 5 here means the first to win 3 rounds; draws are played again. If you choose
  other rules, say so in the README and change the match tests.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
