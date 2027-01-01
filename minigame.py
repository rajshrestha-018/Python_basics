#GUES THE LUCKY NUMBER GAME

import random

def game():
    lucky_num=random.randint(1,100)

    while True:
       user_num=int(input("Guess the lucky number between 1 to 100: "))
       if lucky_num==user_num:
           print("You guessed it right!")
           break
       elif lucky_num>user_num:
           print("Too Low!!!")

       elif lucky_num<user_num:
           print("Too High!!!")  

    print("THANKYOU! for playing the game!")

game()           

