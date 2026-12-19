# Test table (try these by hand too)

## Hints
| Secret | Guess | Expected |
|---|---|---|
| 50 | 70 | Too High |
| 50 | 30 | Too Low |
| 50 | 50 | Correct, with the number of attempts |
| 1 | 2 | Too High |
| 100 | 99 | Too Low |

## Typed input that must not crash or use up an attempt
| Typed | Expected |
|---|---|
| (just Enter) | a short message, then the same question again |
| abc | same |
| 12.5 | same (whole numbers only) |
| 1e3 | same |
| 0 or 101 (range 1-100) | same: outside the range |
| -5 | same |
| " 42 " with spaces | accepted as 42 |

## Levels
| Check | Expected |
|---|---|
| Easy | its own range, for example 1-50, and its own attempt limit |
| Hard | a different range, for example 1-500, and its own limit |
| Run out of attempts | the game says so and shows the number |

## Sample game for the README
Paste a real game from your terminal into a code block, for example:

    Choose a level (easy / hard): easy
    Guess a number from 1 to 50: 25
    Too Low
    ...
