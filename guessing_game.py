import random

easy_words=["apple","bread","chair","duck","house","music","plant","smile","train","water"]
medium_words=["bridge","camera","castle","doctor","galaxy","island","jungle","monkey","planet","rocket","shadow","whisper"]
haed_words=["awkward","blizzard","cryptic","dwarf","gazebo","haphazard","ivory","jinx","labyrinth","mystic","oxygen","pharaoh","puzzling","quartz","rhythm","sphinx","vortex","zephyr"]

print("Welcome to the word guessing game")
print("Choose difficulty level (easy, medium, hard): ")

level=input("Enter difficulty: ").lower()
if level=="easy":
    secret=random.choice(easy_words)
elif level=="medium":
    secret=random.choice(medium_words)
elif level=="hard":
    secret=random.choice(haed_words)
else:
    print("__Invalid choice__")
    print("Defaulting to east level...")
    secret=random.choice(easy_words)
    level="easy"

attempts=0
print("__Guess the secret word__")
print("Difficulty: ",level)
length_word=""
for i in range(len(secret)):
    length_word+="_"
print("Secret word: ",length_word,"\n")

while True:
    print("\nAttempts",attempts)
    guess=input("Enter your guess: ").lower()
    attempts+=1

    if secret==guess:
        print("Congratulations! You guessed it in",attempts,"attempts.")
        break

    hint=""
    for i in range(len(secret)):
        if i<len(guess) and guess[i]==secret[i]:
            hint+=guess[i]
        else:
            hint+="_"
    print("Hint:" +hint)