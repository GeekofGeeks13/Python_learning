#This Program is for simple game of rock papers scissors
def user_choice():
    print("Enter your choice: rock, paper, or scissors")
    user_choice = input().lower()
    while user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice, please try again.")
        user_choice = input().lower()
    return user_choice

def computer_choice():
    import random
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "rock" and computer == "scissors") or (user == "paper" and computer == "rock") or (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

if __name__ == "__main__":
    while True:
      user = user_choice()
      computer = computer_choice()
      print(f"You chose: {user}")
      print(f"Computer chose: {computer}")
      result = determine_winner(user, computer)
      print(result"\n")

        