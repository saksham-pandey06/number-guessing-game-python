'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
import random
randNo=random.randint(1,10)
randN=int(input ("enter your number:"))
if randNo==randN:
    print("you guess corect")
    print("and you win the game:")
else:
    print("not success")
    print("you loss the game:")