import random

def play():
    options = ['rock', 'paper', 'scissors']
    user = input("Choose rock, paper, or scissors: ").lower()

    if user not in options:
        print("Invalid choice! Please choose rock, paper, or scissors.")
        return

    computer = random.choice(options)
    print(f"You chose: {user}")
    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a tie!")
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'scissors' and computer == 'paper') or \
         (user == 'paper' and computer == 'rock'):
        print("You win!")
    else:
        print("You lose!")

# Keep playing until user quits
while True:
    play()
    again = input("Play again? (y/n): ").lower()
    if again != 'y':
        print("Thanks for playing!")
        break
