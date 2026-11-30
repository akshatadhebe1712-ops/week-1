
import random

def guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")
    print("Welcome to the Game!")

    score = 0

    while True:

        print("\nSelect Difficulty Level:")
        print("1. Easy (1-10, 5 attempts)")
        print("2. Medium (1-50, 7 attempts)")
        print("3. Hard (1-100, 10 attempts)")

        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            max_number = 10
            attempts = 5

        elif choice == '2':
            max_number = 50
            attempts = 7

        elif choice == '3':
            max_number = 100
            attempts = 10

        else:
            print("Invalid choice! Try again.")
            continue

        secret_number = random.randint(1, max_number)

        print("\nI have selected a number.")
        print("Guess the number between 1 and", max_number)

        won = False

        for i in range(1, attempts + 1):

            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > max_number:
                print("Enter a number within the given range.")
                continue

            if guess == secret_number:
                print("Congratulations! Correct Guess!")
                print("You guessed it in", i, "attempts.")
                score += 10
                won = True
                break

            elif guess < secret_number:
                print("Hint: Try a HIGHER number!")

            else:
                print("Hint: Try a LOWER number!")

        if not won:
            print("\nGame Over!")
            print("Correct number was:", secret_number)

        print("Your Score:", score)

        again = input("\nDo you want to play again? (yes/no): ")

        if again.lower() != "yes":
            break

    print("\nFinal Score:", score)
    print("Thank you for playing!")


guessing_game()
