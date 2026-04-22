import random

# Options possibles
options = ["rock", "paper", "scissors"]

while True:
   
    player = input("Enter your choice (rock, paper, scissors or quit): ")

    if player == "quit":
        print("Thanks for playing!")
        break

    if player not in options:
        print("Invalid choice, try again.")
        continue

   
    computer = random.choice(options)

    print(f"\nYou chose: {player}")
    print(f"Computer chose: {computer}")

   
    if player == computer:
        print("It's a tie!")#c'est une égalité 
    elif (
        (player == "rock" and computer == "scissors") or
        (player == "scissors" and computer == "paper") or
        (player == "paper" and computer == "rock")
    ):
        print("You win! 🎉")
    else:
        print("You lose! 😢")

    print("-" * 30)