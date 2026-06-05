import random


secret_num = random.randint(1, 100)
print(secret_num)

print("Welcome to the Guessing Game!")


guesses = [0]

while True:

    guess = int(input("Enter your guess: "))

    if guess < 1 or guess > 100:
        print("OUT OF BOUNDS! Please try again.")
        continue

  
    guesses.append(guess)

   
    if guess == secret_num:
        print(f"Correct! You got it in {len(guesses)-1} guesses.")
        break

  
    if len(guesses) == 2:

        if abs(secret_num - guess) <= 10:
            print("WARM!")
        else:
            print("COLD!")

    
    else:

        if abs(secret_num - guess) < abs(secret_num - guesses[-2]):
            print("WARMER!")
        else:
            print("COLDER!")