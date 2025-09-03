'''
1 for snake 
2 for water 
3 for gun
'''
import random
computer=random.randint(1,3)
youstr=input("enter your choice")
youdict={"s":1,"w":2,"g":3}
you=youdict[youstr]
if computer == you:
    print("It's a draw!")
elif (computer == 1 and you == 2) or (computer == 2 and you == 3) or (computer == 3 and you == 1):
    print("You lose!")
else:
    print("You win!")


