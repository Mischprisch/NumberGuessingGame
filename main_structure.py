import argparse
import json
import random
from datetime import datetime

with open("fewest_guesses.json", "r") as f:
    high_scores = json.load(f)

fewest_guesses = high_scores

def save_user_high_scores():
    with open("fewest_guesses.json", "w") as f:
        json.dump(fewest_guesses, f, indent=2)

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
    range_clue = f"\nThe number is between {number_range_negative} and {number_range_positive}"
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
                if total_m == 1:
                    minutes = "minute"
                else:
                    minutes = "minutes"
                if total_s_left == 1:
                    seconds = "second"
                else:
                    seconds = "seconds"
                if total_m == 0:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_s_left} {seconds}.")
                elif total_s_left == 0:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} {minutes}.")
                elif total_m != 0 and total_s_left != 0:
                    print(f"Congratulations! you guessed the correct number in {attempts}. It took you {total_m} {minutes} and {total_s_left} {seconds}.")
                if choice == "1":
                    fge = {"easy_high_score": guesses}
                    fewest_guesses.append(fge)
                    print(fewest_guesses)
                elif choice == 2:
                    fgm = {"medium_high_score": guesses}
                    fewest_guesses.append(fgm)
                elif choice == 3:
                    fgh = {"hard_high_score":guesses}
                    fewest_guesses.append(fgh)
                save_user_high_scores()
                play_again()
                break
            if chances == 1:
                hint = input("Want a hint? ")
                if hint == "yes":
                    random_hint = random.choice(hints)
                    if random_hint == range_clue:
                        print(f"{random_hint}")
                        continue
                    else:
                        print(f"{random_hint}")
                elif hint == "no":
                    pass
                else:
                    print("yes or no")
                    pass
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


def high_score():
    for hs in high_scores:
        if "easy_high_score" in hs:
            ehs = hs["easy_high_score"]
            if hs["easy_high_score"] == 1:
                easy_guesses = "guess"
            else:
                easy_guesses = "guesses"
        elif "easy_high_score" not in hs:
            ehs = "non-existent"
            easy_guesses = ""
        if "medium_high_score" in hs:
            mhs = hs["medium_high_score"]
            if hs["medium_high_score"] == 1:
                medium_guesses = "guess"
            else:
                medium_guesses = "guesses"
        elif "medium_high_score" not in hs:
            mhs = "non-existent"
            medium_guesses = ""
        if "hard_high_score"in hs:
            hhs = hs["hard_high_score"]
            if hs["easy_high_score"] == 1:
                hard_guesses = "guess"
            else:
                hard_guesses = "guesses"
        elif "hard_high_score" not in hs:
            hhs = "non-existent"
            hard_guesses = ""
        print(f"------ HIGH SCORES ------\n"
              f"Easy_mode: {ehs} {easy_guesses}\n"
              f"Medium_mode: {mhs} {medium_guesses}\n"
              f"Hard_mode: {hhs} {hard_guesses}")


def main():
    parser = argparse.ArgumentParser(prog="number guessing game")

    commands = parser.add_subparsers(dest="command",required=True)

    commands.add_parser("start")
    commands.add_parser("high-score")

    args = parser.parse_args()

    if args.command == "start":
        start()
    elif args.command == "high-score":
        high_score()


if __name__ == "__main__":
    main()