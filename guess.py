import random

secret = random.randint(1, 20)
tries = 0

print("I'm thinking of a number from 1 to 20.")

while True:
    guess = input("Your guess: ")

    if not guess.isdigit():
        print("Please type a whole number.")
        continue

    guess = int(guess)
    tries += 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print(f"Correct! You got it in {tries} tries.")
        break