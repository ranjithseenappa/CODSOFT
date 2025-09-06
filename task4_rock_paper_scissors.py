# rock_paper_scissors.py
# Classic Rock-Paper-Scissors Game vs Computer with Score Tracking

import random

choices = ["rock", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)

def get_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

def main():
    print("\n🎮 Welcome to Rock, Paper, Scissors!")
    user_score = computer_score = draws = 0

    while True:
        print("\nChoose: rock, paper, scissors or 'exit' to quit.")
        user_input = input("Your choice: ").strip().lower()

        if user_input == "exit":
            print("\n🏁 Game Over!")
            print(f"✅ You: {user_score} | 🤖 Computer: {computer_score} | 🤝 Draws: {draws}")
            break

        if user_input not in choices:
            print("⚠ Invalid choice. Please choose rock, paper, or scissors.")
            continue

        computer_input = get_computer_choice()
        print(f"🤖 Computer chose: {computer_input}")

        winner = get_winner(user_input, computer_input)

        if winner == "draw":
            print("🤝 It's a draw!")
            draws += 1
        elif winner == "user":
            print("🎉 You win!")
            user_score += 1
        else:
            print("😢 You lose!")
            computer_score += 1

if __name__ == "__main__":
    main()
