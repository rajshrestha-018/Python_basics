# WAF to check if a number is prime or not
def check(num):
    if num<=1:
        print("NOT PRIME")
    else:
        for i in range(2,num):
            if num%i==0:
                print("NOT PRIME!")
                break
        else:
            print("PRIME!") 


num = int(input("Enter a number:"))
check(num)            

