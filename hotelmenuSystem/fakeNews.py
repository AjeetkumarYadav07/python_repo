import random

# create list of indian subjects 
Indian_subjects = ["Virat Kholi" , "Anuska Singh" , "Amar kumar" , "Amabani" , "Tata Sons" , "A Group of Moneky"]
Indian_actions = ["dinner","dinener", "dance" , "kiss" , "coffe"]
Indian_places  = ["in taj hotel Mumbai" , "bich on Nagpur", "play zone Chandigarh", "a red for in Delhi", "railway station Siwan"]


# function for fake news

# resp1 = input("Do you want fake news , (yes or no): ").lower()
# if resp1 == "yes":
#     joke = " ".join([
#         random.choice(Indian_subjects),
#         random.choice(Indian_actions),
#         random.choice(Indian_places)
#     ])
#     print(joke)

    
# else:
#     print("ok byeee")


# while True:
#     resp1 = input("Do you want fake news , (yes or no): ").lower()


#     if resp1 == "yes":
#          joke = " ".join([
#         random.choice(Indian_subjects),
#         random.choice(Indian_actions),
#         random.choice(Indian_places)
#     ])
#          print(joke)
#     else:
#         print("ok byeee")
#         continue
#     resp2 = input("do you want more , (yes or no): ").lower()
#     if resp2 != "yes":
#         break





while True:
    resp1 = input("Do you want fake news , (yes or no): ").lower()

    if resp1 == "yes":
        joke = " ".join([
            random.choice(Indian_subjects),
            random.choice(Indian_actions),
            random.choice(Indian_places)
        ])
        print(joke)

        resp2 = input("do you want more , (yes or no): ").lower()
        if resp2 != "yes":
            break

    else:
        print("ok byeee")
        break