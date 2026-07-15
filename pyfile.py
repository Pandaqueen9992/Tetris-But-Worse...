import random

low = 1
high = 100

number = random.randint(low, high)
guess = int(input("Enter your guess: "))

while guess != number:

    if guess < number:
        guess = int(input("Too low. Try again: "))

    if guess > number:
        guess = int(input("Too high. Try again: "))

    if guess == number:
        guess = print("That's correct! ")