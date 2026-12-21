secret_number = 12
guess_chance = 4
guess_count = 0

print("Welcome to the Number Guessing Game!")

while guess_count < guess_chance:

    guess = int(input("Guess the secret number: "))
    guess_count += 1

    if guess == secret_number:
        print("You win!")
        break

    else:
        print("Incorrect guess! Try again.")

else:
    print("Game over! You have used all your chances.")
    print("The secret number was:", secret_number)
