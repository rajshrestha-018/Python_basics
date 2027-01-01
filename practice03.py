# roll_number = [101,105,102,101,108,105,110]

# unique_roll_number = set(roll_number)

# print(unique_roll_number)

employee =[(101,'Alice', 50000),
      (102,'Bob', 65000), 
      (103,'Charlie', 45000)]


emp_id = int(input("Enter the employee ID to search: "))

for record in employee:
    if record[0] == emp_id:
        print("Employee name:",record[1],"," "Salary:",record[2])
        break
else:
    print("Employee ID not found.")

