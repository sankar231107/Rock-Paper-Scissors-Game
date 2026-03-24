import random

choices = ["rock", "paper", "scissors"]

print("Rock Paper Scissors Game")

while True:
    rounds = input("Choose number of rounds (5 or 10): ")
    if rounds == "5" or rounds == "10":
        rounds = int(rounds)
        break
    else:
        print("Invalid choice! Please enter 5 or 10.")

user_score = 0
computer_score = 0

for i in range(1, rounds + 1):
    print("\nRound", i)

    while True:
        user = input("Enter rock, paper, or scissors: ").lower()
        if user in choices:
            break
        else:
            print("Invalid input! Try again.")

    computer = random.choice(choices)

    print("You chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print("Score -> You:", user_score, "| Computer:", computer_score)

print("\nFinal Result")
print("Your Score:", user_score)
print("Computer Score:", computer_score)

if user_score > computer_score:
    print("You are the winner!")
elif computer_score > user_score:
    print("Computer wins!")
else:
    print("It's a draw!")
