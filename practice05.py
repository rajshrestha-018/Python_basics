#WAF to count the vowels in a string

def count(string):
    count=0
    for i in string:
        if i in 'aeiouAEIOU':
            count+=1
    print("Number of vowels: ", count)

string = input("ENTER a string: ")
count(string)   