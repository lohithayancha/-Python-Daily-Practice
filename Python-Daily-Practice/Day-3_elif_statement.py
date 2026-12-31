num1 = int(input("Give the number: "))
num2 = int(input("Give the number: "))
operator = input("Give the operator: ")

if operator == "+":
    print(f"Addition of 2 numbers is {num1+num2}")
elif operator == "-":
    print(f"Addition of 2 numbers is {num1-num2}")
elif operator == "*":
    print(f"Addition of 2 numbers is {num1*num2}")
elif operator == "/":
    print(f"Addition of 2 numbers is {num1/num2}")
else :
    print("Invalid opeartor.")


# Grade Calcultor
a = int(input("Marks in Maths: "))
b = int(input("Marks in Science: "))
c = int(input("Marks in English: "))

total = a+b+c

average = total/3

percantage = (total/300)*100

if percantage >= 90:
    print("Garde is A.")
elif percantage >= 80 and percantage <=90:
    print("Grade is B")
elif percantage >= 70:
    print("Grade is c")
else:
    print("Pass")
    

print(f"Total :{total} and Percantage is :{percantage}")


#largest Number

a = input("Enter three numbers separated by commas: ")

x, y, z = a.split(",")

num1 = int(x)
num2 = int(y)
num3 = int(z)

if num1 >= num2 and num1 >= num3:
    great = num1

elif num2 >= num1 and num2 >= num3:
    great = num2

else:
    great = num3

print(f"Greatest number in list: {great}")

