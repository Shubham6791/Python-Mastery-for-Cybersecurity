secret_number = 42

while True:
    guess = int(input("Enter your guess: "))
    
    if guess == secret_number:
        print("Correct! You guessed the secret number.")
        break
    elif guess < secret_number:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")
