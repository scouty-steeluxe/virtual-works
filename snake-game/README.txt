VirtualWorks Game Development internship
Task 5: Snake Game
============================================================

A starter split into tested logic and a pygame loop, a test file, sprites and sound effects,
a game-loop diagram, a pygame setup guide and a recording guide.

WHAT IS INSIDE
--------------
- README_template.md
    A README to fill, with the controls and the video link.
- game_loop.png
    The four steps of every frame: events, update, draw, wait.
- preview.png
    What the sprites look like together on the grid.
- pygame_setup.md
    Installing pygame, checking that it works, and fixing the common errors.
- recording_guide.md
    Recording a 20-40 second gameplay video on Windows, macOS or Linux, trimming it, and
    sharing it from Google Drive.
- starter/
    snake_logic.py (movement, growth, collisions, food: the parts the tests check),
    snake_game.py (the pygame window and loop), 32 x 32 sprites (head, body, food, grass)
    and sound effects (start, eat, game over) made by VirtualWorks.
- test_snake_logic.py
    Tests for no reversing, moving, growing only when eating, wall and self collisions, and
    food never on the snake.

USEFUL LINKS
------------
- pygame documentation: https://www.pygame.org/docs/
- OBS Studio (free screen recorder): https://obsproject.com/

HOW TO USE THESE FILES
----------------------
1. Install pygame (pygame_setup.md) and copy the starter folder and test_snake_logic.py into
   your repository.
2. Complete snake_logic.py first and run: python -m unittest -v test_snake_logic
3. Then complete the TODOs in snake_game.py and play.
4. Record 20-40 seconds of play (recording_guide.md) and upload it to Google Drive.

GOOD TO KNOW
------------
- The sprites and sounds were made by VirtualWorks: use them in this project and your
  portfolio (ASSETS_LICENCE.txt).
- Submit the video as a Google Drive link set to "Anyone with the link can view". YouTube
  links are not accepted.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
