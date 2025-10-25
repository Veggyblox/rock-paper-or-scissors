import random

CHOICES = {"r": "rock", "p": "paper", "s": "scissors"}
WIN_SET = {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")}

def normalize_input(user_input: str):
    if not user_input:
        return None
    u = user_input.strip().lower()
    if u in ("q", "quit", "exit"):
        return "quit"
    if u in CHOICES:
        return CHOICES[u]
    if u in CHOICES.values():
        return u
    return None

def get_computer_choice():
    return random.choice(list(CHOICES.values()))

def determine_winner(user: str, comp: str):
    if user == comp:
        return "tie"
    if (user, comp) in WIN_SET:
        return "user"
    return "computer"

def main():
    print("Rock Paper Scissors - type r/p/s or rock/paper/scissors. q to quit.")
    user_score = comp_score = ties = rounds = 0

    n_input = input("Enter best-of rounds (odd number) or press Enter for endless: ").strip()
    best_of = None
    if n_input:
        try:
            n = int(n_input)
            if n > 0 and n % 2 == 1:
                best_of = n
                print(f"First to {n//2+1} wins (best-of-{n}).")
            else:
                print("Invalid best-of; starting endless mode.")
        except ValueError:
            print("Invalid input; starting endless mode.")

    while True:
        try:
            raw = input("Your move (r/p/s or full name, q to quit): ")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        user_choice = normalize_input(raw)
        if user_choice is None:
            print("Invalid input. Try again.")
            continue
        if user_choice == "quit":
            print("Quitting game.")
            break

        comp_choice = get_computer_choice()
        result = determine_winner(user_choice, comp_choice)

        rounds += 1
        if result == "user":
            user_score += 1
            print(f"You chose {user_choice}, computer chose {comp_choice}. You win this round!")
        elif result == "computer":
            comp_score += 1
            print(f"You chose {user_choice}, computer chose {comp_choice}. Computer wins this round.")
        else:
            ties += 1
            print(f"Both chose {user_choice}. It's a tie.")

        print(f"Score -> You: {user_score} | Computer: {comp_score} | Ties: {ties} | Rounds: {rounds}")

        if best_of:
            needed = best_of // 2 + 1
            if user_score >= needed or comp_score >= needed:
                winner = "You" if user_score > comp_score else "Computer"
                print(f"Best-of-{best_of} complete. {winner} wins the match!")
                break

if __name__ == "__main__":
    main()
