import random

numbers = [5, 10, 15, 20, 25, 30, 35, 40]

secret_number = random.choice(numbers)

print("Welcome to the Number Guessing Game!")
print("Guess a number from the list:", numbers)

while True:
    guess = int(input("Enter your guess: "))

    if guess > secret_number:
        print("Your guessed number is higher than the original number.")
    elif guess < secret_number:
        print("Your guessed number is smaller than the original number.")
    else:
        print("🎉 Congratulations! You guessed the correct number.")
        break

