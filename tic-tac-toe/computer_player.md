# The computer player

Priority, checked in this order:
1. Win: if one of the computer's moves completes a line, play it.
2. Block: otherwise, if the other player could complete a line on their next move, take that square.
3. Otherwise, a random free square (random.choice).

## The method: try each square on a copy
```text
for each free square s:
    copy = board.copy()
    copy[s] = me
    if winner(copy) == me: return s          # 1. win
for each free square s:
    copy = board.copy()
    copy[s] = other
    if winner(copy) == other: return s       # 2. block
return random.choice(free squares)           # 3. anything
```
Work on a copy, so testing a square never changes the real board.

## Why win before block?
If the computer can win now, the game ends; blocking would let the other player continue. The test positions
include boards where both are possible: only the winning square is accepted there.

## When blocking is not enough
If the other player has two ways to win at once (a "fork"), blocking one still loses. The test accepts
either block. Going further (making forks, taking the centre first) is a nice extra for your README.
