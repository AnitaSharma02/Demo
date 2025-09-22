import random

while True:
    num=(input("Enter number of dice to roll: "))

    if num=='y':
            dice= random.randint(1,6)
            dice2=random.randint(1,6)
            print("You rolled a ", dice, " and a ", dice2)

    elif num=='n':
            print("Exiting")
           
