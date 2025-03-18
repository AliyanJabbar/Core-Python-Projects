from the_hangman_wordlist import HangmanWordlist
import string


def hangman():
    # initilizing a word list
    wordlist = HangmanWordlist()
    difficulty = "easy"
    word = wordlist.pull_word(difficulty).upper()

    wordLetters = set(word)  # letters in the word
    alphabet = set(string.ascii_uppercase)  # all english alphabet
    usedLetters = set()  # what the user has guessed

    lives = 7

    while len(wordLetters) > 0 and lives > 0:
        print("---------------Guess It-----------------")
        print("Lives you have: ", lives)
        if len(usedLetters) > 0:

            print(
                "What You Have Guessed: ", " ".join(usedLetters)
            )  # what user have guessed
        else:
            print("What You Have Guessed: Nothing")

        # now I want to replace the usedLetter with the position of the wordLetter for this we will use list as it is ordered
        wordList = [
            wordLetters if wordLetters in usedLetters else "-" for wordLetters in word
        ]
        print("Current Word: ", " ".join(wordList))

        userLetter = input("Guess a letter: ").upper()
        # we cannot use "-" for lists but can for sets
        if userLetter in alphabet - usedLetters:
            usedLetters.add(userLetter)
            if userLetter in wordLetters:
                wordLetters.remove(userLetter)
            else:
                lives -= 1
                print(userLetter, " is not in the word!")

        elif userLetter in usedLetters:
            print("\nYou have already guessed that character!")

        else:
            print("\nInvalid Input. Try again!")
        # getting user input
    if lives == 0:
        print("You died!! The correct word was:", word)
        return
    else:
        print(f"You guessed {word} right!!")


hangman()
