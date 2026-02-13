import random

lowest_num = 1
highest_num = 1000
answer = random.randint(lowest_num,highest_num)
guesses = 0
is_running = True

print("Number Guessing Game")
print(f"Pick a Number between {lowest_num} and {highest_num}")

while True:

    guess = input("Please Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print("That number is out of range")
            print(f"Please Pick a Number between {lowest_num} and {highest_num}")
        elif guess < answer:
            print("oooff-Too Low! Try Again")
        elif guess > answer:
            print("oooff-Too high! Try Again")
        else:
            print(f"Nice! The Correct Answer is {answer}")
            print(f"This is HOW Long it Tooks YOUU {guesses}")
            break
    else:
        print("I said pick a number! Try Again")
        print(f"Please Pick a Number between {lowest_num} and {highest_num}")
