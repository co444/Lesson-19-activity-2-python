import random
while True:
    user_action = input("enter a choice(rock,paper,scissors): ")
    possible_actions = ["rock" , "paper" , "scissors"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou choose {user_action} , computer has chosen {computer_action}")
    if user_action == computer_action:
        print(f"Both players have selected {user_action}. It's a tie")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissor , you have won")
        else:
            print("Paper covers rock , you lose")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock , you have won")
        else:
            print("scissors cut paper , you lose")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors cut paper , you have won")
        else:
            print("rock smashes scissors , you lose")
        play_again = input("Play again? (y/n): ")
        if play_again != "y":
            break