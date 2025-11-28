# /usr/bin/env python3

import random
import json
import os
import sys, signal

SAVE_FILE = "game_save.json"


def def_handler(sig, frame):
    print("\n\nExiting the game......")
    sys.exit(1)

# Ctrl+C
signal.signal(signal.SIGINT, def_handler)

# ======================================================
#                    SAVE AND LOAD SYSTEM
# ======================================================

def save_data(data):
    """Save last game and result cleanly."""
    clean_data = {
        "last_game": data.get("last_game", "").strip(),
        "result": data.get("result", "").strip()
    }

    with open(SAVE_FILE, "w") as f:
        json.dump(clean_data, f, indent=4)

    print("[+] Data saved successfully.\n")


def load_data():
    """Load saved game data if it exists."""
    if not os.path.exists(SAVE_FILE):
        print("[!] No saved data found.\n")
        return None

    with open(SAVE_FILE, "r") as f:
        data = json.load(f)

    print("[>] Data loaded successfully.\n")
    return data

# ======================================================
#                 GUESS THE NUMBER GAME
# ======================================================

def guess_the_number():
    """Main 'Guess The Number' game with 5 attempts."""
    print("\n\t\t=== GAME: Guess The Number ===\t\t\n")
    number = random.randint(1, 100)
    attempts = 5

    print("I'm thinking of a number between 1 and 100. You have 5 attempts!\n")

    for i in range(attempts):
        guess = input(f"[>>] Attempt {i+1}/{attempts}: ").strip()

        if not guess.isdigit():
            print("\n[!] Invalid input. Please enter a number.\n")
            continue

        guess = int(guess)

        if guess < number:
            print("\nHigher ⬆\n")
        elif guess > number:
            print("\nLower ⬇\n")
        else:
            print("\n🎉 Correct! You guessed the number.\n")
            save_data({"last_game": "Guess The Number", "result": "Won Guess The Number"})
            return

    print(f"❌ Out of attempts. The number was {number}.\n")
    save_data({"last_game": "Guess The Number", "result": "Lost Guess The Number"})

# ======================================================
#                   MATH CHALLENGE GAME
# ======================================================

def math_challenge():
    """Math challenge: 3 attempts per question. Changes question if all attempts fail."""
    print("\n\t\t=== GAME: Math Challenge ===\t\t\n")

    # List of questions
    questions = [
        {"text": "(x * 5) - 20 = 5", "solution": 5},
        {"text": "(x * 4) - 7 = 20", "solution": 27},
        {"text": "What number plus 15 equals 40?", "solution": 25},
        {"text": "What number multiplied by 6 gives 54?", "solution": 9},
    ]

    for q in questions:
        print(f"\nSolve this equation:\n{q['text']}\n")
        attempts = 3
        for i in range(attempts):
            answer = input(f"\n[>>] Attempt {i+1}/{attempts}: ").strip()
            if not answer.isdigit():
                print("\n[!] Invalid input. Numbers only.\n")
                continue
            if int(answer) == q["solution"]:
                print("🎉 Correct! Excellent.\n")
                save_data({"last_game": "Math Challenge", "result": "Won Math Challenge"})
                return
            else:
                print("❌ Incorrect.\n")
        print("❌ You failed all attempts for this question. Next question...\n")

    print("❌ You failed all questions. Better luck next time!\n")
    save_data({"last_game": "Math Challenge", "result": "Lost Math Challenge"})

# ======================================================
#                        GAME OPTIONS
# ======================================================

def main_menu():
    """Displays and manages the options."""
    while True:
        print("\n\t\t######### WELCOME TO THE GUESS THE NUMBER AND MATHS GAME ##########\n")
        print("\n\t\t====== GAME OPTIONS ======\n")
        print("1. Play Guess The Number")
        print("2. Play Math Challenge")
        print("3. Load Saved Data")
        print("4. Quit")

        option = input("\n[>>] Choose an option: ").strip()

        if option not in ["1", "2", "3", "4"]:
            print("⚠ Invalid option. Try again.\n")
            continue

        if option == "1":
            guess_the_number()
        elif option == "2":
            math_challenge()
        elif option == "3":
            data = load_data()
            if data:
                print(f"Last Game Played: {data.get('last_game', 'No data')}")
                print(f"Result: {data.get('result', 'No data')}\n")
            else:
                print("[!] No save data found.\n")
        elif option == "4":
            print("Goodbye! 👋")
            break

# ======================================================
# Start the game program
# ======================================================
main_menu()

