VirtualWorks Game Development internship
Task 4: Tic Tac Toe Game
============================================================

A starter (text and optional tkinter window), test positions with answers, a test file, the
winning-lines diagram and a guide to the computer player.

WHAT IS INSIDE
--------------
- README_template.md
    A README to fill, with places for a win and a draw.
- computer_player.md
    The win, block, random order and the "try each free square on a copy" method.
- starter/
    tictactoe.py (board, LINES, winner(), is_draw(), computer_move(), the game loop) and an
    optional tkinter window that reuses those functions.
- test_positions.json
    22 boards for the winner check, 8 for the draw check and 24 computer-move positions
    (win, block or free square), with the right answers.
- test_tictactoe.py
    Tests your LINES, winner(), is_draw() and computer_move() with every position in
    test_positions.json.
- winning_lines.png
    The 8 winning lines with the square numbers 0 to 8 of a list-based board.

HOW TO USE THESE FILES
----------------------
1. Copy the starter folder, test_tictactoe.py and test_positions.json into your repository.
2. Complete the TODOs in tictactoe.py.
3. Run the tests from the folder that holds your game file and the test file: python -m
   unittest -v.
4. Optional: complete tictactoe_gui_starter.py for a window version.
5. Take screenshots of a win and a draw for the README.

GOOD TO KNOW
------------
- Boards in test_positions.json use "." for an empty square; the test turns it into your
  EMPTY value.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
