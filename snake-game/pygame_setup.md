# pygame setup

## Install
    python -m pip install pygame

Using `python -m pip` installs into the same Python that runs your game. Check it:

    python -c "import pygame; print(pygame.version.ver)"
    python -m pygame.examples.aliens        (a small demo game that comes with pygame)

## Common problems
| Problem | Fix |
|---|---|
| ModuleNotFoundError: No module named 'pygame' | You installed into another Python. Use python -m pip install pygame with the same python you run the game with |
| pip tries to build pygame and fails | Your Python may be newer than the latest pygame wheels. Install the community edition: python -m pip install pygame-ce (you still write import pygame) |
| The window opens and closes at once | An error happened: run it from a terminal to read the message |
| The game is too fast or too slow | Change FPS (moves per second) |
| No sound | The game still works; load_sound() returns None when sound is not available |
| Window "Not responding" | The loop must call pygame.event.get() every frame |
