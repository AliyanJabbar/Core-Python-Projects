import random

wins = 0
lose = 0
tie = 0


def play():
    global wins, lose, tie  # Declare global variables

    # Taking input from user
    user = input(
        "What's your choice? 'r' for rock, 'p' for paper, 's' for scissors, 'q' to quit: "
    ).lower()

    if user == "q":  # If the user enters 'q', exit the game
        print("\nGame Over! Here are your final results:")
        print(f"You won {wins} times")
        print(f"You lost {lose} times")
        print(f"You tied {tie} times")
        exit()  # Exit the script

    if user not in ["r", "p", "s"]:  # Validate input
        print("❌ Invalid choice! Please choose 'r', 'p', 's', or 'q' to quit.")
        return None

    # Generate computer choice
    computer = random.choice(["r", "p", "s"])
    print(f"Computer chose: {computer}")

    if user == computer:
        tie += 1
        print("It's a tie!")
    elif isWin(user, computer):
        wins += 1
        print("🎉 You Won!")
    else:
        lose += 1
        print("😞 You Lost!")


def isWin(player, opponent):
    # Winning conditions: r > s, s > p, p > r
    return (
        (player == "r" and opponent == "s")
        or (player == "s" and opponent == "p")
        or (player == "p" and opponent == "r")
    )


def final():
    print("Welcome to Rock-Paper-Scissors!")
    while True:  # Infinite loop
        play()


final()
