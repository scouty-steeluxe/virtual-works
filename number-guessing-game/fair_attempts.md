# Fair attempt limits

The best strategy is to halve the range every time: guess the middle, then the middle of the half that is
left. With n possible numbers the worst case needs ceil(log2(n + 1)) guesses.

| Range | Numbers | Guesses needed in the worst case |
|---|---|---|
| 1-10 | 10 | 4 |
| 1-50 | 50 | 6 |
| 1-100 | 100 | 7 |
| 1-500 | 500 | 9 |
| 1-1000 | 1000 | 10 |

## Choosing limits
- A limit equal to the worst case means a perfect player always wins, and anyone else can lose.
- Easy: a few extra attempts (for example 1-50 with 10).
- Hard: a large range with a tight limit (for example 1-500 with 9 or 10).
- Explain your choice in the README in one sentence.

## Check yourself
Play a hard game using only halving. Did you always win within the limit? If not, the limit is too low.
