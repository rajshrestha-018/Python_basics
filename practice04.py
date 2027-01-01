# WAF to check if a number is even or odd

def check(num):
    if num%2==0:
        print("EVEN")
    else:
        print("ODD")

num = int(input("Enter a number: "))
check(num)