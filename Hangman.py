import random

def play_hangman():
    word_list = ["apple", "banana", "orange", "grape", "watermelon"]
    secret_word = random.choice(word_list).lower()
    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6
    display = ['_'] * len(secret_word)

    print("Welcome to Hangman!")
    print(' '.join(display))

    while incorrect_guesses < max_attempts:
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input. Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    display[i] = guess
            print(' '.join(display))
            if "_" not in display:
                print("Congratulations! You guessed the word:", secret_word)
                return
        else:
            incorrect_guesses += 1
            print("Incorrect guess. Attempts remaining:", max_attempts - incorrect_guesses)
            print(' '.join(display))

    print("You ran out of attempts. The word was:", secret_word)

if __name__ == "__main__":
    play_hangman()