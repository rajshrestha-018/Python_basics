#WAF to return the average if a list of marks is passes as parameters
def average(marks):
    average = sum(marks)/len(marks)
    print("Average marks: ", average)

marks = [45, 67, 89, 90, 78]
average(marks)
