# NUMBER GUESSING GAME
import random
#Define smaller and larger numbers to guess
smaller = int(input("Enter the smaller number: "))
larger = int(input("Enter the larger number: "))
myNumber = random.randint(smaller, larger)
count = 0
#User input, you will be told if you are above or below the target number
while True:
    count += 1
    userNumber = int(input("Enter your guess: "))
    if userNumber < myNumber:
        print("Too small")
    elif userNumber > myNumber:
        print("Too large")
    else:
        print("You've got it in", count, "tries!")
        break
#Computer input, have computer gues with you as well and let you know which number computer guessed
    computerNumber = int(random.randint(smaller, larger))
    print(f"Computer number is {computerNumber}")
    if computerNumber < myNumber:
        print("Computer too small")
    elif computerNumber > myNumber:
        print("Computer too large")
    else:
        print("Computer got it in", count, "tries!")
        break