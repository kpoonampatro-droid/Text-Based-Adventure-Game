"""
PS 25 - Text-Based Adventure Game
Language : Python 3
Concepts : Conditions, Loops, Functions, Random

The player starts in the Forest with Health 100 and Score 0 and chooses
where to go from a menu:
    1 - Cave  : a monster attacks (10-40 damage). If the player survives,
                they find a key (+20 score).
    2 - River : the player finds a treasure (+50 score).
    3 - Quit  : leave the adventure.
The game ends when the player quits or Health reaches 0.
"""

import random

# ---------------------------------------------------------------------------
# Game settings
# ---------------------------------------------------------------------------
START_HEALTH = 100      # Set to 30 to reproduce Test Case 2
START_SCORE = 0

MIN_DAMAGE = 10
MAX_DAMAGE = 40

TEST_MODE = False       # Set to True to fix monster damage for testing
FIXED_DAMAGE = 30       # Damage used when TEST_MODE is True

KEY_SCORE = 20
TREASURE_SCORE = 50


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------
def get_monster_damage():
    """Return monster damage: random 10-40, or fixed 30 in test mode."""
    if TEST_MODE:
        return FIXED_DAMAGE
    return random.randint(MIN_DAMAGE, MAX_DAMAGE)


def show_menu():
    """Display the choices available in the forest."""
    print("\nYou are in the Forest. Where do you want to go?")
    print("1. Cave")
    print("2. River")
    print("3. Quit")


def get_choice():
    """Read and validate the player's menu choice.

    Returns 1, 2 or 3 for a valid choice, or None for invalid input.
    """
    try:
        raw = input("Choice: ").strip()
    except EOFError:            # no more input (e.g. piped test input)
        return 3

    if raw in ("1", "2", "3"):
        return int(raw)

    print("Invalid choice. Enter 1, 2 or 3.")
    return None


# ---------------------------------------------------------------------------
# Place functions
# ---------------------------------------------------------------------------
def cave(health, score):
    """Cave: a monster attacks; if the player survives, they find a key."""
    damage = get_monster_damage()
    health = max(0, health - damage)
    print(f"Monster attacks! Damage: {damage}. Health: {health}")

    if health > 0:
        score += KEY_SCORE
        print(f"You found a key! Score: {score}")

    return health, score


def river(health, score):
    """River: the player finds a treasure."""
    score += TREASURE_SCORE
    print(f"You found a treasure! Score: {score} | Health: {health}")
    return health, score


def forest():
    """Forest: starting place and main game loop."""
    health = START_HEALTH
    score = START_SCORE

    print("=" * 40)
    print("   TEXT-BASED ADVENTURE GAME")
    print("=" * 40)
    print(f"You start with Health: {health} and Score: {score}")

    while health > 0:
        show_menu()
        choice = get_choice()

        if choice is None:          # invalid input -> no health lost
            continue

        if choice == 1:
            health, score = cave(health, score)
        elif choice == 2:
            health, score = river(health, score)
        else:                       # choice == 3
            print(f"You left the adventure. Final score: {score} | Health: {health}")
            return

    # Loop ended because health reached 0
    print(f"Game Over! Final score: {score}")


# ---------------------------------------------------------------------------
# Program entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    forest()
