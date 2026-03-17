import random


def display_heading():
    print("Guess the number!")

def play_game(limit):
    number = random.randint(1, limit)
    print(f"I'm thinking of a number from 1 to {limit}")

    tries = 0

    while True:
        guess = int(input("Your guess: "))
        tries += 1

        if guess > number:
            print("Too high.")
        elif guess < number:
            print("Too low.")
        else:
            print(f"You guessed it in {tries} tries.")
            break

display_heading()

while True:
    limit = int(input("Enter the limit: "))
    play_game(limit)

    again = input("Would you like to play again? (y/n): ").lower()

    if again != 'y':
        print("Bye!")
        break
