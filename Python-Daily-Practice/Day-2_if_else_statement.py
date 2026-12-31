                 # Codes of Day 2 if else statements

#Example 1
password = input("Enter your password: ")

has_digit = any(char.isdigit() for char in password)

has_special = any(not char.isalnum() for char in password)

if has_digit and has_special:
    print("Valid Password")
else:
    print("Invalid Password")

#Example 2
num = int(input("Enter the Number:"))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

#Example 3
num = int(input("Enter the number:"))
if num % 400 == 0:
    print("The year is leap year.")
else:
    print("The year is not leap year.")

#Example 4
num = int(input("Enter the Number:"))
if num >=10 and num <=99:
    print("The number", num, "is two digit number.")
else:
    print("The number", num, "is not two digit number.")

#Example 5
current = int(input("Enter the current water level:"))
capacity = int(input("Enter the capacity of the tank:"))
if current >= capacity:
    print("The tank is full.")
else:
    print("The tank is not full.")

#Example 6
weight = int(input("Enter the flight passenger can carry in kg:"))
if weight <= 15:
    print("The passenger can carry the luggage.")
else:
    print("The passenger cannot carry the luggage.")

#Example 7
balance = int(input("Enter the balance:"))
amount = int(input("Enter the amount to withdraw:"))
if amount <= balance:
    print("The withdrawal is successful.")
else:
    print("The withdrawal is not successful.")

#Example 8
cgpa = float(input("Enter the cgpa: "))
if cgpa >= 8.0:
    print("The student is eligible for scholarship.")
else:
    print("The student is not eligible for scholarship.")

#Example 9
balance = int(input("Enter account balance: "))
amount = int(input("Enter withdrawal amount: "))
minimum = int(input("Enter minimum balance: "))
if balance - amount >= minimum:
    print("Withdrawal successful")
else:
    print("Insufficient balance")

#Example 10
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
if a == b == c and a > 0:
    print("Can form equilateral triangle.")
else:
    print("Can'nt form equilateral triangle.")

#Example 11
age = int(input("Enter your age: "))
student = input("Are you a student? (yes/no): ")
if student == "yes" or age >= 60:
    print("Congratulations! You are eligible for a discount.")
else:
    print("Sorry! You are not eligible for a discount.")


#Example 12
budget = int(input("Enter the amount: "))
p1 = int(input("Enter the coast of p1: "))
p2 = int(input("Enter the coast of p2: "))
total = p1 + p2
if  budget >= total:
    print("Enough amount to buy p1 & p2.")
else:
    print("No enough amount to buy p1 & p2.")


#Example 13
payment_day = int(input("Enter payment day: "))
due_day = int(input("Enter bill due day: "))
if payment_day <= due_day:
    print("Payment completed on time.")
else:
    print("Payment is late.")

#Example 14
ticket = input("Do you have a valid ticket? (yes/no): ")
vip = input("Do you have a VIP pass? (yes/no): ")

if ticket == "yes" or vip == "yes":
    print("You are allowed to enter the concert.")
else:
    print("Sorry! Entry is not allowed.")

#Example 15
num = int(input("Enter a number: "))
if num % 4 == 0 or num % 6 == 0:
    print("Number is divisible by 4 or 6.")
else:
    print("Number is not divisible by 4 or 6.")
