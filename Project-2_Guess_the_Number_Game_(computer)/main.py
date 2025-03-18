import random


def guess(x):
    random_num = random.randint(1, x)
    num_guessed = 0  # initial vlaue to be zero
    while random_num != num_guessed:
        try:
            num_guessed = int(
                input(f"Guess a number between 1-{x}: ")
            )  # reassigning the value to the value user guessed
            if num_guessed + 1 == random_num or num_guessed - 1 == random_num:
                print("you are too close!")
            elif random_num > num_guessed:
                print("clue: number guessed is smaller!")
            elif random_num < num_guessed:
                print("clue: number guessed is larger!")
        except ValueError:
            print("Please enter a valid number!")
            continue

    print(f"Congrats! You have guessed the number {random_num} correctly!")


guess(10)
