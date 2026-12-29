# Take price of 3 products as input (eg - 99.5, 23.75, 16.15)
# • print the total Bill amount
# • print the average price
# Take a superhero name as input & check if it starts withiS / 's' or not.

maida = int(input("Enter price of maida: "))
sugar = int(input("Enter price of sugar: "))
coffee = int(input("Enter price of coffee: "))

total_bill = maida+sugar+coffee
average_price = total_bill/3

print("Total Bill Amount:", total_bill)
print("Average Price:", average_price)

name = input("Enter a superhero name: ")
print(name.startswith('S') or name.startswith('s'))