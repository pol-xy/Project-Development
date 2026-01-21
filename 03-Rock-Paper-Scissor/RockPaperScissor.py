import random

CHOICES = ['rock', 'paper', 'scissors']
CHOICE_MAP = {'r': 'rock', 'p': 'paper', 's': 'scissors'}
WINS = {('rock', 'scissors'), ('paper', 'rock'), ('scissors', 'paper')}

def player_choice(user_input):
    choice = CHOICE_MAP.get(user_input.lower())
    return choice if choice in CHOICES else None

def play_round(user, computer):
    if user == computer:
        return "It's a tie!"
    return "You win!" if (user, computer) in WINS else "Computer wins!"


def main():
    print("=" * 55)
    print("\n         Welcome to Rock, Paper, Scissors Game!\n")
    print("=" * 55)
    
    while True:
        user_input = input("\nEnter choice ('r' rock, 'p' paper, or 's' scissor) 'x' to quit: ").strip()
        
        if user_input.lower() == 'x':
            print("Thanks for playing!")
            break
        
        user = player_choice(user_input)
        if not user:
            print("Invalid choice. Try again.")
            continue
        
        computer = random.choice(CHOICES)
        result = play_round(user, computer)
        
        print(f"You: {user} vs. Computer: {computer}")
        print(f"Result: {result}")

if __name__ == "__main__":
    main()
