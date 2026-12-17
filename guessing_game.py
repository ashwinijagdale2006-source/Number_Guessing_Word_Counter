
import random

def number_guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    score = 100

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100")
    print("You have 5 attempts!")

    while attempts < 5:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100!")
                continue

            attempts += 1

            if guess == secret_number:
                print("Congratulations! Correct guess!")
                score = 100 - ((attempts - 1) * 10)
                print("Your score:", score)
                return

            elif guess < secret_number:
                print("Too low! Try again.")

            else:
                print("Too high! Try again.")

            print("Attempts remaining:", 5 - attempts)

        except ValueError:
            print("Please enter a valid whole number!")

    print("\nGame Over!")
    print("The correct number was:", secret_number)
    print("Your score: 0")


# Start the game
if __name__ == "__main__":
    number_guessing_game()
