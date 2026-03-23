'''
1 for snake
-1 for water
0 for gun 

'''
import random
random_num = random.choice([1 , -1 , 0])
computer = random_num


user = input("Enter your choice (s = snake, w = water, g = gun): ")

dictionary = {
    "s": 1,
    "w": -1,
    "g": 0
}

reverse = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

you = dictionary[user]

print(f"You chose {reverse[you]} and computer chose {reverse[computer]}")

if(computer == you):
    print("Draw match")

else:
    if(computer == -1 and you == 1):
        print("You win!")

    elif(computer == 1 and you == -1):
        print("You lose!")

    elif(computer == 1 and you == 0):
        print("You win!")

    elif(computer == 0 and you == 1):
        print("You lose!")

    elif(computer == 0 and you == -1):
        print("You win!")

    elif(computer == -1 and you == 0):
        print("You lose!")

    else:
        print("Something went wrong")