#Week 1: Introduction to Python Programming
# Python Variables 
#    Python variables are used to store data values in a program. 
#    A variable acts like a container that holds information which can be used and changed during program execution.
#    > Rules for Naming Variables:
#         Must start with a letter or underscore (_).
#         Cannot start with a number.
#         Can contain letters, numbers, and underscores.
#         Variable names are case-sensitive (age and Age are different).

#example
age = 20
Age = 25
print(age)  # 20
print(Age)  # 25
===========================================================================
# > Common Data Types Stored in Variables:
     int – integers (10, 25)
     float – decimal numbers (3.5)
     str – text ("Hello")
     bool – True or False
===========================================================================
# > Operators in Python
#   Operators are symbols used to perform operations on variables and values in Python.

# Types of Operators
     Arithmetic Operators: + , - , * , / , % , ** , //
     Comparison Operators: == , != , > , < , >= , <=
     Logical Operators: and , or , not
     Assignment Operators: = , += , -= , *=
#    Operators help perform calculations, comparisons, and logical decisions in programs.
===========================================================================
#  > Input and Output in Python
   Input and output are used to interact with the user.
   Input: The input() function is used to take input from the user.
   Output: The print() function is used to display output
# Example:
# name = input("Enter your name: ")
# print("Hello", name)
===========================================================================
# > Conditional Statements
#     Conditional statements are used to make decisions in a program based on conditions.
# Common conditional statements:

     if
     if-else
     if-elif-else
# example: 
age = 18
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")
===========================================================================
# > Loops in Python
#    Loops are used to repeat a block of code multiple times.
# Types of loops:
   for loop – used when the number of iterations is known.
   while loop – used when the condition controls the repetition.

# Example:
for i in range(5):
    print(i)

#Output:
0
1
2
3
4
===========================================================================
# > Why Python is Popular:
# It is easy to understand and beginner-friendly
# Can be dynamically typed (no need to declare data types explicitly)
# Has large community and strong library support
# It is used in multiple domains like:
#     Web development, Data analysis, Automation, Artificial Intelligence, GUI applications, Game development, etc.
===========================================================================
# Summary:
# In Python, several basic concepts are used to build programs.
#  Operators are symbols used to perform operations on variables and values, such as arithmetic, comparison, and logical operations.
#  Input and Output allow interaction between the user and the program. The input() function is used to take input from the user, and the print() function is used to display results.
#  Conditional Statements are used to make decisions in a program. Statements like if, if-else, and if-elif-else execute different blocks of code based on conditions.
#  Loops are used to repeat a block of code multiple times. Common loops include for and while.

# Overall, these concepts help in performing calculations, taking user input, making decisions, and repeating tasks, which are essential for writing efficient Python programs.
=============================================xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx=============================================
# Hands-On: Write basic Python programs (e.g., temperature converter,calculator).
# > temperature converter

# This program converts temperature between Celsius and Fahrenheit.

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    c = float(input("Enter temperature in Celsius: "))
    f = (c * 9/5) + 32
    print("Temperature in Fahrenheit:", f)

elif choice == 2:
    f = float(input("Enter temperature in Fahrenheit: "))
    c = (f - 32) * 5/9
    print("Temperature in Celsius:", c)

else:
    print("Invalid choice")
==========================================
# > Simple Calculator

print("Select Operation")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Floor Division")

choice = int(input("Enter your choice (1/2/3/4/5): "))

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

if choice == 1:
    print("Result =", n1 + n2)
elif choice == 2:
    print("Result =", n1 - n2)
elif choice == 3:
    print("Result =", n1 * n2)
elif choice == 4:
    print("Result =", n1 / n2)
elif choice == 5:
    print("Result =", n1 // n2)
else:
    print("Invalid choice")
=================================================
# >> Client Project: Create a basic data processing script (e.g., calculating the average temperature).

# Basic Data Processing Script: Calculating Average Temperature
# (This small script demonstrates how data can be collected, processed, and analyzed.)

n = int(input("Enter the number of days: "))

temperatures = []

for i in range(n):
    temp = float(input(f"Enter temperature for day {i+1}: "))
    temperatures.append(temp)

total = sum(temperatures)
average = total / n

print("Temperatures:", temperatures)
print("Average temperature:", average)
=============================================xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx=============================================

