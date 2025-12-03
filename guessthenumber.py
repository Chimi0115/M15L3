import random
dice = random.randint(0,20)
print("The number is between 0-20,You have 10 guesses, Guess it!")
for i in range(0,11):
    num = int(input("Enter a number"))
    if num==dice:
        print("Spot On!!")
    elif num>dice:
        print("the number is less then what you have entered")
    elif num<dice:
        print("the number is greater then what you have entered")
    else:
        print("ERROR")
