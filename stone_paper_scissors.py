import random

'''

Stone = -1
paper = 0
Scissor = 1

'''
play_again = "yes"

your_score = 0
computer_score = 0

while play_again == "yes":

    computer = random.choice([-1,0,1])
    youstr = input("Enter your choice: ").lower()
    yourDict = {"stone": -1,"paper": 0,"scissor":1}
    reverseDict = {-1:"stone",0:"paper",1:"scissor"}

    if youstr not in yourDict:
        print("Invalid choice! Please enter stone, paper, or scissor.")
    else:
        you = yourDict[youstr]

        print(f"You choosed {reverseDict[you]} and computer choosed {reverseDict[computer]}. ")

        if you == computer:
            print("It's a draw.")
        else:
            if(computer - you == -1 or computer - you == 2):
                print("You won.")
                your_score+=1
            else:
                print("Computer won.")
                computer_score+=1
            
            # if (computer == -1) and (you==0): #-1
            #     print("You won.")
            # elif (computer == -1) and (you == 1): #-2
            #     print("Computer won. ")
            #     print("You lost. ")
            # elif (computer == 0) and (you == -1): #1
            #     print("Computer won. ")
            #     print("You lost. ")
            # elif (computer == 0) and (you == 1): #-1
            #     print("You won.")
            # elif (computer == 1) and (you == -1): # 2
            #     print("You won. ")
            # elif (computer == 1) and (you == 0): #1
            #     print("Computer won. ")
            #     print("You lost. ")
            # else:
            #     print("Something went wrong.")

    print("\n----- SCOREBOARD -----")
    print(f"Your score: {your_score}")
    print(f"Computer score: {computer_score}")
    print("----------------------")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    print()


# shorter version of the same if else!!

# if(computer - you == -1 or computer - you == 2):
#     print("You won.")
# else:
#     print("Computer won.")
