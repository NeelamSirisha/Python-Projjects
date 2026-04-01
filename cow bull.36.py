from random import randint

def random():
    while True:
        n=str(randint(100,999))
        if not(n[0]==n[1] or n[1]==n[2] or n[0]==n[2]):
            return n

name=input("Welcome to the cows and bulls game\nPlease enter your name:")
print("Hi ",name,", Lets start the game..",sep="")
chances=5
cows,bulls=0,0
ran_number=str(random())
while chances>0:
    print("You have totally",chances,"chances left.")
    guess_number=str(input("Enter your guess number:"))
    if ran_number==guess_number:
        print("Great! your guess number is matched.")
        break
    else:
        for i in range(0,36)
