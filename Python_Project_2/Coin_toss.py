# This Program is for simple coin toss game
import random

def user_choice():
    print("Enter your choice : heads or tails ")
    user_choice = input().lower()
    while user_choice not in ["heads", "tails"]:
        print("Invalid choice, please try again.")
        user_choice = input().lower()
    return user_choice

def toss_result():
    return random.choice(["heads", "tails"])

if __name__ == "__main__":
    while True:
        user = user_choice()
        result = toss_result()
        print(f"You chose: {user}")
        print(f"The coin landed on: {result}")
        if user == result:
            print("You win!\n")
        else:  
            print("Computer wins!\n")



