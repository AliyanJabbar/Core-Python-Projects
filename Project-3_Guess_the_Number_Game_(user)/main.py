import random
import time


def computer_guess(x):
    print(
        f"Suppose a number between 1-{x}. I will guess your number! Keep it secret as I am very clever"
    )
    time.sleep(10)
    low = 1
    high = x + 1
    feedback = ""
    while feedback != "c":
        try:
            if low > high:
                print("You may have given incosistent feedback.Let's Start over!")
                computer_guess(x)
                return
            elif low != high:
                guess = random.randint(low, high)
            else:
                guess = low  # low = high

            feedback = input(f"is {guess} High (H), Low (L) or correct (C)?").lower()
            if feedback == "h":
                high = guess - 1
            elif feedback == "l":
                low = guess + 1
            elif feedback == "c":
                print(f"WooHoo, I guessed the number {guess} correctly!")
            else:
                print("Plese enter H, L, or C only!")
                continue
        except ValueError:
            print("something went wrong! Please Try again")
            computer_guess(x)


computer_guess(1000)
