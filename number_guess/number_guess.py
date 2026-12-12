import random

lowest_num = 1
highest_num = 100
max_guesses = 3

random_num = random.randint(lowest_num, highest_num)
guesses = 0
is_valid = True

print(f"Select a number between {lowest_num} and {highest_num}, {max_guesses} attempts.")

while is_valid:
    try:
        guess = int(input("Guess number: "))
    except ValueError:
        print("Invalid number, try again.")
        continue

    guesses = guesses + 1

    if guess < lowest_num or guess > highest_num:
        print(f"Try again. A number should be between {lowest_num} and {highest_num}.")
    elif guess < random_num:
        print("Low number")
    elif guess > random_num:
        print("High number")
    else:
        print(f"Correct number: {random_num}")
        print(f"Guesses {guesses} attempts.")
        is_valid = False

    if is_valid and guesses >= max_guesses:
        print(f"No attempts left. Correct number: {random_num}.")
        is_valid = False