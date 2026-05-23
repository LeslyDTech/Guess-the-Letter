# Membership operators = used to test whether a value or variable is found in a sequence
# (string, list, tuple, set, or dictionary)
# 1. in
# 2. not in

word = "Spider-Man"

while True:
    letter = input("Guess a letter in the secret word: ")

    if letter in word:
        print(f"There is a {letter}")
    else:
        print(f"{letter} was not in the word")

    if letter not in word:
        print("Hint: Marvel Hero")

    if letter == "q":
        break

