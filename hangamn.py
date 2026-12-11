#Hangman Game
## Description
#A python-based Hangan game where players guess letters to identify a hidden word.

import random 
# List of 5 predefined words
words = ["python", "language", "programming", "coding", "developer"]

#selecct a random word
select_word = random.choice(words)

#store guessed letters
guessed_letters = []

#maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0
Remaining_attempts = max_attempts-wrong_guesses

print("============================")
print("     WELCOME TO HANGMAN")
print("============================")
print("guess the hidden word!")
print("you have 6 incorrect guesses")

#game loop
while wrong_guesses < max_attempts:
    #Display the hidden word
    display_word = ""

    for letter in select_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_"

    print("\nWord:", display_word)
    print("Guessed letters:", guessed_letters)
    print("Remaining attempts:", max_attempts-wrong_guesses)

    #check whether the player won
    if "-" not in display_word:
        print("\nCongratulations! You won!")
        break
    #Get user input
    guess = input("Enter one letter: ").lower()

    #validate input
    if len(guess)!= 1 or not guess.isalpha():
        print("Please enter a single alphabet letter!")
        continue

    #check repeated guesses
    if guess in guessed_letters:
        print("you already guessed this letter!")
        continue

    #store guessed letter 
    guessed_letters.append(guess)

    #check the guessed letter
    if guess in select_word:
        print("correct guess!")
    else:
        print("wrong guess!")
        wrong_guesses += 1

    #check game result
    if wrong_guesses == max_attempts:
        print("\nGame Over!")
        print("correct word:", select_word)

    print("\nThank you for playing Hangman!")


            
