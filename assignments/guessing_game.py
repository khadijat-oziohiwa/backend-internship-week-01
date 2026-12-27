#Number guessing game: the computer picks a number and the player guesses it
import random

secret = random.randint(1, 100) # Generates a random secret number between 1 and 100
attempts = 0

while True:
    answer = input("Guess a number from 1 to 100, or type 'q' to give up: ").strip().lower() #Keeps the game running until the player guesses correctly or quits

    if answer == 'q': #Allows the player to quit the game
        print(f"No wahala. The number was {secret}")
        break

    try:
        guess = int(answer) # Converts the player input into an integer
    except ValueError: # Handles invalid input such as entering random letters or negative numbers that is not a whole number
        print("Please enter a whole number")
        continue

    attempts += 1    # Increases the attempt counter after a valid guess

    if guess > secret:     # Checks if guess is higher than the secret number
        print(f"Too high. Attempts so far: {attempts}")
    elif guess < secret:   # Checks if guess is lower than the secret number
        print(f"Too low. Attempts so far: {attempts}")
    else:      # Runs when the player guesses the correct number
        print(f"Correct! You got it in {attempts} attempts!")
        break