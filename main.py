import random

print("Welcome to Number Guessing Game!")
random_num= random.randint(1, 100)
users_guess= int(input("Select a number ranging from 1 to 100: "))
user_attempts= 0

while users_guess!= random_num:
    if users_guess<1 or users_guess>100:
        print("Selected number is not from selecting range.")
        users_guess= int(input("Select again a number ranging from 1 to 100: "))
        user_attempts+= 1
        continue
    else :
            if users_guess > random_num:
             print("You have guessed a greater number.")
            elif users_guess < random_num:
             print("You have guessed a smaller number.")
    users_guess= int(input("Select again a number ranging from 1 to 100: "))
    user_attempts+= 1

user_attempts+= 1
print("You have guessed the correct number in ",user_attempts ,"number of attemps.")