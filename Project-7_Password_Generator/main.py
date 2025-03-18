import random


def passwgen():
    print("\n~~~~~~~~~~~~!Welcome To Password Generator!~~~~~~~~~~~~\n")
    condition = True
    while condition:
        try:
            numberOfPasswords = int(
                input("Enter Number Of Passwords to Generate (max: 100): ")
            )
            if numberOfPasswords > 100:
                print("Number Of Passwords must be less than 100!")
                return
            elif numberOfPasswords <= 0:
                print(
                    "Number Of Passwords must be a positive integer, greater than zero(0)!"
                )
                return

            numberOfCharsInPassword = int(
                input("Enter length of each password (max: 100): ")
            )
            if numberOfCharsInPassword > 100:
                print("Password's length must be less than 100!")
                return
            elif numberOfCharsInPassword <= 0:
                print(
                    "Password's length must be a positive integer, greater than zero(0)!"
                )
                return

            chars = "1234567890/~!@%$^&*?abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
            print("\nHere You Go: ")
            for _ in range(numberOfPasswords):
                passwords = ""
                for _ in range(numberOfCharsInPassword):
                    passwords += random.choice(chars)
                print(passwords)
                condition = False
        except ValueError:
            print("The Value must be a number!")
            return


passwgen()
