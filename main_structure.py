import argparse
import random
from datetime import datetime

def start():
    print("\nWelcome to the Number Guessing Game!\n"
          "I'm thinking of a number between 1 and 100.\n"
          "You have to guess the correct number in x amount of guesses.\n\n"
          "Please select the difficulty level:\n"
          "1. Easy (10 chances)\n"
          "2. Medium (5 chances)\n"
          "3. Hard (3 chances\n")
    choose_difficulty()


def choose_difficulty():
        choice = input("Enter your choice: ")
        if choice == "1":
            print("\nGreat! You have selected the easy difficulty level.\n"
                    "Lets start the game!\n")
            game(choice)
        elif choice == "2":
            print("\nGreat! You have selected the medium difficulty level.\n"
                  "Lets start the game!\n")
            game(choice)
        elif choice == "3":
            print("\nGreat! You have selected the hard difficulty level.\n"
                    "Lets start the game!\n")
            game(choice)
        else:
            print("Enter a number between 1-3")
            choose_difficulty()


def game(choice):
    a = datetime.now().replace(hour=0,microsecond=0)
    number = random.randint(1,100)
    random_digit = (random.choice(str(number)))
    digit_clue = f"\nOne of the digits is a {random_digit}"
    number_range_negative = random.choice([number-5,number-4,number-3,number-2])
    number_range_positive = random.choice([number+2,number+3,number+4,number+5])
    range_clue = f"The number is between {number_range_negative} and {number_range_positive}"
    hints = [digit_clue,range_clue]
    if choice == "1":
        chances = 10
    elif choice == "2":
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
                play_again()
                break
            if chances == 1:
                hint = input("Want a hint? ")
                if hint == "yes":
                    random_hint = random.choice(hints)
                    if random_hint == range_clue:
                        print(f"\n{random_hint}")
                        continue
                    else:
                        print(f"\n{random_hint}")
                elif hint == "no":
                    pass
                else:
                    print("yes or no")
                    pass
            if guess < 1 or guess > 100:
                print("Number is between 1 and 100 you silly goose")
                chances += 1
                guesses -= 1
                continue
            if guess < number:
                print(f"The number is greater than {guess}.")
            elif guess > number:
                print(f"The number is less than {guess}.")
            elif guess == number:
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
                play_again()
                break
        except ValueError:
            print("Enter a number you silly goose.")
            chances += 1
            guesses -= 1


def play_again():
    yes_or_no = input("Play again? ")
    if yes_or_no == "yes":
        start()
    elif yes_or_no == "no":
        print("Thanks for playing!")
        return
    else:
        print("yes or no")
        play_again()


parser = argparse.ArgumentParser(prog="number guessing game")

commands = parser.add_subparsers(dest="command",required=True)

start_game = commands.add_parser("start")

args = parser.parse_args()

def main():
    if args.command == "start":
        start()


if __name__ == "__main__":
    main()