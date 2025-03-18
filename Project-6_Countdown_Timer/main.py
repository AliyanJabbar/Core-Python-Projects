import time


def count_down(seconds):
    while seconds:
        min, sec = divmod(seconds, 60)
        timer = "{:02d}:{:02d}".format(min, sec)
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1
    print("Timer Completed!")


userInput = int(input("Enter Time in seconds: "))
count_down(userInput)
