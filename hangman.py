
import random

words = ["button", "screen", "flower", "planet", "rocket"]

word = random.choice(words)

guessed = []
attempts = 6

print("===== HANGMAN GAME =====")
print("Guess the 6-letter word!")

while attempts > 0:

    display = ""

    i = 0
    while i < len(word):
        if word[i] in guessed:
            display = display + word[i] + " "
        else:
            display = display + "_ "
        i = i + 1

    print("\nWord:", display)
    print("Attempts left:", attempts)

    if "_" not in display:
        print("Congratulations! You won!")
        break

    guess = input("Enter one letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
    elif len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet!")
    else:
        guessed.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts = attempts - 1

if attempts == 0:
    print("Game Over!")
    print("The word was:", word)
