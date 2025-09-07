import random

number_to_guess = random.randint(1, 100)

while True:
    try:
        guess = int(input('Guess a number between 1 and 100: '))
    except ValueError:
        print("Please Enter a Valid Number ")

    if guess < number_to_guess:
        print("Too low")
    elif guess > number_to_guess:
        print("Too high")
    elif guess == 101:
        break
    else:
        print("Correct! , You have one the Game !!! ")

