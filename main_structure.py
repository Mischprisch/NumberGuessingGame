import argparse
import random
from datetime import datetime

def start():
    print("\nWelcome ot the Number Guessing Game!\n"
          "I'm thinking of a number between 1 and 100.\n"
          "You have to guess the correct number in x amount of guesses.\n\n"
          "Please select the difficulty level:\n"
          "1. Easy (10 chances)\n"
          "2. Medium (5 chances)\n"
          "3. Hard (3 chances\n")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("\nGreat! You have selected the easy difficulty level.\n"
                "Lets start the game!\n")
        game(choice)
    elif choice == 2:
        print("\nGreat! You have selected the medium difficulty level.\n"
              "Lets start the game!\n")
        game(choice)
    elif choice == 3:
        print("\nGreat! You have selected the hard difficulty level.\n"
                "Lets start the game!\n")
        game(choice)
    else:
        pass


def game(choice):
    if choice is None:
        return
    a = datetime.now().replace(hour=0,microsecond=0)
    number = random.randint(1,100)
    digit_clue = (random.choice(str(number)))
    if choice == 1:
        chances = 10
    elif choice == 2:
        chances = 5
    else:
        chances = 3
    guesses = 0
    while True:
        try:
            chances -= 1
            guesses += 1
            guess = int(input("Enter your guess: "))
            if chances == 0 and guess is not number:
                print("\nGame over. (0 chances left)")
                play_again = input("Play again? ")
                if play_again == "yes" or "Yes":
                    start()
                else:
                    print("Bye!")
                break
            elif guess < 0 or guess > 100:
                print("Number is between 0 and 100, chance has not been used")
                chances += 1
                continue
            elif guess < number:
                print(f"The number is greater than {guess}.")
            elif guess > number:
                print(f"The number is less than {guess}.")
            elif chances == 1:
                hint = input("Want a hint? (1 chance left) ")
                if hint == "yes":
                    print(f"One of the digits is a {digit_clue}")
                pass
            else:
                b = datetime.now().replace(hour=0,microsecond=0)
                diff = b - a
                total_s = diff.total_seconds()
                total_m = total_s // 60
                total_s_left = total_s % 60
                if guesses == 1:
                    attempts = f"{guesses} attempt"
                else:
                    attempts = f"{guesses} attempts"
                if total_m > 1 and total_s_left > 1:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} minutes and {total_s_left} seconds.")
                elif total_m == 1 and total_s_left > 1:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} minute and {total_s_left} seconds.")
                elif total_m > 1 and total_s_left == 1:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} minutes and {total_s_left} second.")
                elif total_m == 1 and total_s_left == 1:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} minute and {total_s_left} second.")
                elif total_m == 0 and total_s_left > 1:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_s_left} seconds.")
                elif total_m == 0 and total_s_left == 1:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_s_left} second.")
                elif total_m > 1 and total_s_left == 0:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} minutes.")
                elif total_m == 1 and total_s_left == 0:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} minute.")
                play_again = input("Play again? ")
                if play_again == "yes":
                    start()
                else:
                    print("Thanks for playing!")
                    break
        except ValueError:
            print("Enter a number you silly goose.")
            print("Game over.")
            return


parser = argparse.ArgumentParser(prog="number guessing game")

commands = parser.add_subparsers(dest="command",required=True)

start_game = commands.add_parser("start")

args = parser.parse_args()

if args.command == "start":
    start()