import os, random

COLORS = ["R", "G", "B", "Y", "W", "O"]

def set_code_length_and_tries():
    """Let players choose the game difficulty."""
    while True:
        try:
            code_length = int(input("Enter code length (e.g. 4, 5, or 6): "))
            if code_length <= 0:
                print("Code length must be positive.")
                continue
            tries = int(input("Enter number of tries (e.g. 8, 10, 12): "))
            if tries <= 0:
                print("Tries must be positive.")
                continue
            return code_length, tries
        except ValueError:
            print("Please enter valid numbers.")

def choose_mode():
    """Choose between Two-Player or AI mode."""
    while True:
        mode = input("Play mode? (1 = Two-Player, 2 = vs AI): ").strip()
        if mode in ["1", "2"]:
            return int(mode)
        print("Invalid choice. Please type 1 or 2.")

def set_code(code_length):
    """Player 1 sets the secret code."""
    while True:
        code = input(f"Player 1, enter the secret code ({code_length} colors, space separated): ").upper().split()
        if len(code) != code_length:
            print(f"Code must be {code_length} colors long.")
            continue
        if any(c not in COLORS for c in code):
            print("Invalid color(s) in code. Try again.")
            continue
        os.system("cls" if os.name == "nt" else "clear")  # clear screen
        return code

def generate_code(code_length):
    """AI generates a random code."""
    return [random.choice(COLORS) for _ in range(code_length)]

def guess_code(code_length):
    """Player makes a guess."""
    while True:
        guess = input(f"Enter your guess ({code_length} colors): ").upper().split()
        if len(guess) != code_length:
            print(f"You must guess {code_length} colors.")
            continue
        if any(c not in COLORS for c in guess):
            print("Invalid color(s) in guess. Try again.")
            continue
        return guess

def check_code(guess, real_code):
    """Check guess against the real code, return (correct_pos, incorrect_pos)."""
    color_counts = {}
    correct_pos = 0
    incorrect_pos = 0

    for color in real_code:
        color_counts[color] = color_counts.get(color, 0) + 1

    # First pass: correct positions
    for i in range(len(real_code)):
        if guess[i] == real_code[i]:
            correct_pos += 1
            color_counts[guess[i]] -= 1

    # Second pass: correct colors wrong position
    for i in range(len(real_code)):
        if guess[i] != real_code[i] and color_counts.get(guess[i], 0) > 0:
            incorrect_pos += 1
            color_counts[guess[i]] -= 1

    return correct_pos, incorrect_pos

def game():
    print("🎮 Welcome to Mastermind 🎮")
    print("Valid colors:", *COLORS)

    # Choose game settings
    code_length, tries = set_code_length_and_tries()
    mode = choose_mode()

    # Decide code based on mode
    if mode == 1:
        print(f"\nPlayer 1 will secretly set a {code_length}-color code. Player 2 has {tries} tries.\n")
        code = set_code(code_length)
    else:
        print(f"\nAI has generated a {code_length}-color secret code. You have {tries} tries to guess it.\n")
        code = generate_code(code_length)

    # Gameplay loop
    for attempt in range(1, tries + 1):
        guess = guess_code(code_length)
        correct_pos, incorrect_pos = check_code(guess, code)

        if correct_pos == code_length:
            print(f"🎉 You guessed the code in {attempt} tries!")
            break

        print(f"Attempt {attempt}/{tries} → Correct Positions: {correct_pos}, Wrong Positions: {incorrect_pos}")
    else:
        print("❌ Out of tries!")
        print("The secret code was:", *code)

if __name__ == "__main__":
    game()
