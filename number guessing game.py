import random
number_guessing_game=random.randint(1,1000)
user_guessing=int(input("inter your number:"))
while True:
    if user_guessing<number_guessing_game:
        print("number is low")
    if user_guessing>number_guessing_game:
        print("number is hi")
    if user_guessing==number_guessing_game:
        print("Well done")
        number_guessing_game=random.randint(1,1000)
    user_guessing=int(input("inter new number:"))