# Text-Based Adventure Game

A console adventure game written in Python 3 (Problem Statement 25).
You start in the Forest with Health 100 and Score 0, then choose where to go:

1. **Cave:** a monster attacks for 10-40 damage. If you survive, you find a key (+20 score).
2. **River:** you find a treasure (+50 score).
3. **Quit:** leave the adventure and see your final score.

The game ends when you quit or your Health reaches 0.

## Concepts used
Conditions, loops, functions, the `random` module, input validation

## How to run
    python Adventure_game.py

## Test mode
At the top of the file, set `TEST_MODE = True` to fix monster damage at 30,
and change `START_HEALTH` (for example to 30) to test the Game Over case.

## Author
K Poonam Patro, Rungta International Skills University