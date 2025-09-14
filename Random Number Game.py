import random
import json

def save_score(player_name, score):
    new_entry = {
        "name": player_name,
        "score": score
    }
    try:
        with open("scores.json", "r") as file:
            scores = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        scores = []
    scores.append(new_entry)
    with open("scores.json", "w") as file:
        json.dump(scores, file, indent=4)

def show_scores():
    try:
        with open("scores.json", "r") as file:
            scores = json.load(file)
        scores.sort(key=lambda x: x["score"], reverse=True)
        print("\nHigh Scores (highest first):")
        for entry in scores:
            print(f"{entry['name']}: {entry['score']}")
    except (FileNotFoundError, json.JSONDecodeError):
        print("No scores yet!")

def play_game():
    while True:
        try:
            min_val = int(input("Enter the minimum number for the range: "))
            max_val = int(input("Enter the maximum number for the range: "))
            if min_val >= max_val:
                print("Minimum must be less than maximum. Please try again.")
                continue
            break
        except ValueError:
            print("Please enter valid integers for the range.")

    secret_number = random.randint(min_val, max_val)
    attempts = 0

    while True:
        guess = input(f"Guess a number between {min_val} and {max_val}: ")
        try:
            guess = int(guess)
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            max_possible_score = (max_val - min_val + 1) * 10
            score = max(int(max_possible_score / attempts), 1)
            print(f"Your score: {score}")
            player_name = input("Enter your name: ")
            save_score(player_name, score)
            break

def main():
    print("Welcome to the Number Guessing Game!")
    show_scores()
    while True:
        play_game()
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            print("Thank you for playing!")
            break

if __name__ == "__main__":
    main()