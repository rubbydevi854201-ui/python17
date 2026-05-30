import random

while True:
    user_actions = input("enter a choice(rock,paper,scissors): ")
    possible_actions = ["rock","paper","scissors"]

    computer_action = random.choice(possible_actions)
    print(f"\nyou chose{user_actions},computer chose{computer_action}")

    if user_actions ==computer_action:
        print(f"Both players selected{user_actions}. It's a tie!")
    elif user_actions == "rock":
        if computer_action== "scissors":
            print("Rock snashes scissors! You win!")

        else:
            print("paper cover rock! you lose.")

    elif  user_actions=="paper":
        if computer_action == "rock":
            print("paper cover rock! You win!")
        else:
            print("scissors cuts paper! you lose!")
    elif user_actions == "scissors":
        if computer_action == "paper":
            print("scessors cuts paper! you win!")

