
                # .....(Part A).....

# Q1. Create a variable name and store your name in it. Print the variable.

name = "asif uddin"
print ("my name is : ",name)

# Q2. Create two variables age and height. Print both values.

age = 20
height = 5.6
print("age is : ",age)
print("height is : ",height)

# Q3. Store a number in a variable and print its data type using type.
num = 100
print("number is:",num)
print("data type is: ",type(num))

# Q4.Create a variable is student and store True in it. Print the value.

is_student = True
print("it is : ",is_student)

# Q5.Take one number from the user and store it in a variable. Print the number

num = input("enter number: ")
print("number is: ",num)

                # .....(Part B).....

# Q6. Take two numbers from the user and print their sum.

num1 = int(input("enter num1: "))
num2 = int(input("enter num2: "))
print("the sum = ",num1+num2)

# Q7. Take two numbers and check which one is greater using if.

num1 = int(input("enter num1: "))
num2 = int(input("enter num2: "))
if (num1>num2):
    print("A is greater")
else:
    print("B is greater")

# Q8. Take one number and check whether it is even or odd.

a = int(input("enter a number: "))
if a % 2 == 0:
    print("number is even")
else:
    print("number is add")

# Q9. Take marks as input and print:
# • Pass if marks are 50 or above
# • Fail otherwise
n = int(input("enter a number: "))
if n>50:
    print("you are pass")
else:
    print("you are fail")

# Q10. Take a number and check:
# • Less than 10
# • Equal to 10
# • Greater than 10

n = int(input("enter a number "))
if n<10:
    print ("number is less then 10")
elif n==10:
    print("number is equal to 10")
elif n>10:
    print("number is geater then 10")



                # (Mini Project ) 
                
# Project Title: Check Positive or Negative Number
# Task:
# • Take one number from the user
# • Use an if-else statement
# • Print hether the number is Positive or Negative 
#  
number = int(input("neter a nuber"))
if number>=0:
    print ("number is positive")
else:
    print ("number is nagitive")