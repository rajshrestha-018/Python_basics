def cal_gst(price): #parameters
    new_price = price + price * 0.18
    print("Price after GST: ", new_price)

#FUNCTION CALL n
cal_gst(200)     #arguments

#------------------------------------
#module function
from math import sqrt
#print(dir(math)) #list of all functions in math module
print(sqrt(16)) 

import random
print(random.randint(1,100)) #random number between 1 to 100