"""Task 3 - Guess the Number and Word Scramble (core Python only)."""

import random

WORDS = ["python", "javascript", "java", "automation", "pytest", "guvi", "selenium"]
LOW, HIGH = 1, 100


def guess_the_number():
    """Play Guess the Number until the secret number is found."""
    secret = random.randint(LOW, HIGH)
    attempts = 0
    print(f"\nI have picked a number between {LOW} and {HIGH}.")

    while True:
        raw_guess = input("Enter your guess: ").strip()

        # Keep the game running when the player types something that is not a number.
        try:
            guess = int(raw_guess)
        except ValueError:
            print("That is not a whole number. Please try again.")
            continue

        attempts += 1
        if guess > secret:
            print("Too High")
        elif guess < secret:
            print("Too Low")
        else:
            print(f"Correct! You found the number in {attempts} attempt(s).")
            break


def word_scramble():
    """Play Word Scramble using the words in WORDS."""
    word = random.choice(WORDS)
    scrambled = list(word)

    # Shuffle again if the letters happen to come back in the original order.
    while True:
        random.shuffle(scrambled)
        if "".join(scrambled) != word:
            break

    print("\nGuess the original word from these letters:")
    print("  " + "".join(scrambled))

    while True:
        raw_guess = input("Your guess: ")
        # Ignore case and any extra spaces around or inside the answer.
        guess = "".join(raw_guess.split()).lower()

        if guess == word:
            print(f"Congratulations! The word was '{word}'.")
            break

        print("That is not correct. Give it another try.")


def main():
    """Let the player choose which game to play."""
    print("=== Core Python Games ===")

    while True:
        print("\n1. Guess the Number")
        print("2. Word Scramble")
        print("3. Quit")
        choice = input("Choose a game (1-3): ").strip()

        if choice == "1":
            guess_the_number()
        elif choice == "2":
            word_scramble()
        elif choice == "3":
            print("Thanks for playing.")
            break
        else:
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
