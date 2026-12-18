==================== WEEK – 1 ====================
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
------------------------------------------------------
# > Common Data Types Stored in Variables:
     int – integers (10, 25)
     float – decimal numbers (3.5)
     str – text ("Hello")
     bool – True or False
------------------------------------------------------
# > Operators in Python
#   Operators are symbols used to perform operations on variables and values in Python.

# Types of Operators
     Arithmetic Operators: + , - , * , / , % , ** , //
     Comparison Operators: == , != , > , < , >= , <=
     Logical Operators: and , or , not
     Assignment Operators: = , += , -= , *=
#    Operators help perform calculations, comparisons, and logical decisions in programs.
------------------------------------------------------
#  > Input and Output in Python
   Input and output are used to interact with the user.
   Input: The input() function is used to take input from the user.
   Output: The print() function is used to display output
# Example:
# name = input("Enter your name: ")
# print("Hello", name)
------------------------------------------------------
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
------------------------------------------------------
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
------------------------------------------------------
# > Why Python is Popular:
# It is easy to understand and beginner-friendly
# Can be dynamically typed (no need to declare data types explicitly)
# Has large community and strong library support
# It is used in multiple domains like:
#     Web development, Data analysis, Automation, Artificial Intelligence, GUI applications, Game development, etc.
------------------------------------------------------
# Summary:
# In Python, several basic concepts are used to build programs.
#  Operators are symbols used to perform operations on variables and values, such as arithmetic, comparison, and logical operations.
#  Input and Output allow interaction between the user and the program. The input() function is used to take input from the user, and the print() function is used to display results.
#  Conditional Statements are used to make decisions in a program. Statements like if, if-else, and if-elif-else execute different blocks of code based on conditions.
#  Loops are used to repeat a block of code multiple times. Common loops include for and while.

# Overall, these concepts help in performing calculations, taking user input, making decisions, and repeating tasks, which are essential for writing efficient Python programs.
=======================================================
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
------------------------------------------------------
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

==================== WEEK – 2 ====================
# Data Structures and Functions
# During Week-2, I am focusing on understanding Python data structures and writing reusable functions for data transformation and cleaning.

# > Python Data Structures
1️. List (Mutable Collection)
# A list in Python is an ordered collection that allows storing multiple values inside a single variable. Lists are changeable (mutable) and can contain duplicate elements.

# Example:

fruits = ["apple", "banana", "mango"]
print(fruits)

#Key Features:
# It is Ordered, Allows duplicates & Can be modified
------------------------------------------------------
2️. Tuple (Immutable Collection)
# A tuple is similar to a list but cannot be modified once created.

# Example:

colors = ("red", "green", "blue")
print(colors)

# Key Features:
# It is Ordered, Immutable & Allows duplicates
------------------------------------------------------
3. Dictionary (Key–Value Pair)
# A dictionary stores data in key-value format.

# Example:

student = {
    "name": "Ravi",
    "age": 21
}
print(student)

# Key Features:
# Keys must be unique and immutable, such as strings or numbers.
# Dictionaries internally use Hashing to implement key value pairs.
# Values can be of any data type, including mutable and immutable types.
# Dictionaries allow data to be accessed using keys instead of numeric indexes.
------------------------------------------------------
4️. Set (Unique Collection)
# A set stores only unique values and does not maintain order.

# Example:

numbers = {1, 2, 3, 3}
print(numbers)

# Key Features:
# It is Unordered, No duplicates and Mutable
------------------------------------------------------
5. Functions in Python
# A function is a reusable block of code designed to perform a specific task. Functions improve code reusability, readability, and maintainability.
# Functions are defined using the def keyword.

# Example:
def greet():
    print("Hello, welcome!")

# Calling a Function
# To use a function, we call it by its name.

# Example:
greet()

# Function with Parameters
# Functions can take inputs (parameters).

# Example:
def add(a, b):
    result = a + b
    print("Sum =", result)
# add(5, 3)

# Function with Return Value
# Functions can return values using return.

# Example:
def multiply(a, b):
    return a * b

result = multiply(4, 3)
print(result)

# Advantages of Functions
# Code reusability
# Better program organization
# Reduces repetition
# Improves readability
------------------------------------------------------
6. Lambda Functions
# In Python, a lambda function is a small anonymous (nameless) function used to perform simple operations. It is written in one line using the keyword lambda.

# Syntax
# lambda arguments : expression

# Example
add = lambda a, b: a + b
print(add(5, 3))

# Output:8

# Example 2
square = lambda x: x * x
print(square(4))

# Output:16

# Characteristics of Lambda Functions
# Anonymous – no function name.
# Single expression only.
# Used for short and simple operations.
# Often used with functions like map(), filter(), and sorted().
------------------------------------------------------
7. Recursion
# In Python, recursion is a technique where a function calls itself to solve a problem. It is commonly used to solve problems that can be broken down into smaller similar subproblems.

# Structure of Recursion
# A recursive function has two important parts:

# Base Case – condition where the function stops calling itself.
# Recursive Case – the function calls itself with a smaller input.

# Example: Factorial Using Recursion
def factorial(n):
    if n == 1:          # Base case
        return 1
    else:
        return n * factorial(n-1)   # Recursive call

# num = 5
# print("Factorial =", factorial(num))

# Output
# Factorial = 120

# Advantages
# Makes code shorter and easier to understand for some problems.
# Useful for problems like factorial, Fibonacci series, and tree traversal.
------------------------------------------------------    
8. List Comprehension
# In Python, list comprehension is a short and concise way to create lists using a single line of code. It helps make the code simpler and more readable.

# Syntax
# [expression for item in iterable if condition]
# Example 1: Creating a List
numbers = [x for x in range(5)]
print(numbers)

# Output
# [0, 1, 2, 3, 4]

# Example 2: Squares of Numbers
squares = [x*x for x in range(1,6)]
print(squares)

# Output
# [1, 4, 9, 16, 25]

# Example 3: List with Condition
even = [x for x in range(10) if x % 2 == 0]
print(even)

# Output
# [0, 2, 4, 6, 8]

# Advantages
# Shorter code
# Easy to read
# Faster list creation

========================================================
# Hands-On: Work with data structures and write functions for data transformations (e.g., sum of squares, filtering).
# Sum of Squares
def sum_of_squares(numbers):
    total = 0
    for n in numbers:
        total += n * n
    return total

nums = [2, 4, 6, 8, 10]
print(sum_of_squares(nums))

Filtering Even Numbers
def filter_even(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return result

nums = [21, 22, 23, 42, 98, 77]
print(filter_even(nums))

========================================================
# Client Project: Write a script for data cleaning (e.g., remove duplicates, filter data).
# This script removes duplicates, filters invalid values, and keeps values greater than 10.

def clean_and_filter(data):
    data = list(set(data))  # Remove duplicates
    
    cleaned = []
    for item in data:
        if isinstance(item, (int, float)) and item >= 0:
            cleaned.append(item)

    filtered = []
    for item in cleaned:
        if item > 10:
            filtered.append(item)

    return filtered

numbers = [5, 15, 20, 25, 20, -3, "a", 30, 12, 23, 37]
result = clean_and_filter(numbers)
print("Cleaned & Filtered Data:", result)

Explanation:

set() removes duplicates
isinstance() keeps only numeric values
Negative values are removed
Values greater than 10 are retained

==================== WEEK – 3 ====================
# NumPy and Pandas for Data Manipulation
# During Week-3, I am  working with NumPy and Pandas, which are essential libraries for data analysis.

1.NumPy
# NumPy is a powerful Python library used for numerical computations. It is optimized for handling arrays and performing mathematical operations efficiently.
# Key Features:
# Fast n-dimensional arrays
# Vectorized operations
# Broadcasting
# Linear algebra functions
# Statistical tools

#Creating a NumPy Array:

import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(arr)

# Types of NumPy Arrays:
# 1. One-Dimensional Array:
arr = np.array([10, 20, 30])

# 2. Two-Dimensional Array
arr = np.array([[1, 2, 3], [4, 5, 6]])

# Basic Operations
a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

print(a + b)
print(a - b)
print(a * b)
print(a / b)

# Aggregation Functions
arr = np.array([4, 8, 11, 20, 18])

print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))

# NumPy Broadcasting :
# In NumPy used with Python, broadcasting is a technique that allows arrays of different shapes or sizes to perform mathematical operations together.

# Example: Broadcasting Between Arrays
import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([10])

result = arr1 + arr2
print(result)

# NumPy automatically expands the scalar value across all elements.
------------------------------------------------------
2. Pandas
# Pandas is a data manipulation and analysis library built on top of NumPy.
# It provides two main data structures:
 Series (1D)
 DataFrame (2D)

# Creating a DataFrame
import pandas as pd
data = {
    "Student": ["Asha", "Ravi", "Meena"],
    "Marks": [85, 95, 90]
}

df = pd.DataFrame(data)
print(df)

# Basic Operations in Pandas
1. Viewing Data
print(df.head())
print(df.info())
print(df.describe())

2. Filtering Data
df[df["Marks"] > 85]

3. Handling Missing Values
df = df.fillna(0)

4. Removing Duplicates
df = df.drop_duplicates()

# Pandas Series 
# In pandas used with Python, a Series is a one-dimensional data structure that stores data in a single column with labels called indexes.
# It is similar to a column in a table or a list with labels.

# Indexing in Python Data Structures 
# In Python, indexing is the process of accessing individual elements of a data structure using their position (index number). Indexing is commonly used in lists, tuples, strings, and arrays.

# Example with a List
numbers = [10, 20, 30, 40]

print(numbers[0])  # first element
print(numbers[2])  # third element


#Negative Indexing
numbers = [10, 20, 30, 40]

print(numbers[-1])  # last element
print(numbers[-2])  # second last element

# Output
# 40
# 30

# Data Grouping 
# In pandas used with Python, data grouping is the process of grouping data based on one or more columns and then performing operations like sum, mean, count, or average on those groups.
# This is done using the groupby() function.
# Example:
import pandas as pd
data = {
    "Department": ["IT", "HR", "IT", "HR", "Finance"],
    "Salary": [50000, 40000, 60000, 45000, 55000]
}

df = pd.DataFrame(data)
result = df.groupby("Department")["Salary"].mean()
print(result)

# Output
# Department
# Finance    55000
# HR         42500
# IT         55000
===============================================================
# Hands-On: Perform operations with NumPy and manipulate datasets with Pandas.

# NumPy is mainly used for numerical calculations, while Pandas is used for handling and analyzing datasets.
# Operations with NumPy
# NumPy helps perform fast mathematical operations on arrays.

import numpy as np
arr = np.array([10, 20, 30, 40])
print("Array:", arr)
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))

#Output
# Array: [10 20 30 40]
# Sum: 100
# Mean: 25.0
# Maximum: 40

# Manipulating Dataset with Pandas
# Pandas helps create, analyze, and manipulate tabular datasets.
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Kiran"],
    "Marks": [85, 78, 90]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

print("Average Marks:", df["Marks"].mean())
print("Maximum Marks:", df["Marks"].max())

# Output
# Dataset:
#     Name  Marks
# 0   Asha     85
# 1   Ravi     78
# 2  Kiran     90
# Average Marks: 84.33
# Maximum Marks: 90
------------------------------------------------------------------
# Client Project: Clean and aggregate a dataset (e.g., remove missing values,calculate averages).
# Cleaning and Aggregating a Dataset using pandas 
# In Python, data cleaning means removing errors, missing values, or duplicates from a dataset, while aggregation means summarizing data using operations like sum, average, or count.

# Example Dataset Cleaning and Aggregation
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Asha", "Kiran", None],
    "Marks": [85, 78, 85, 90, 70]
}

df = pd.DataFrame(data)

# Data Cleaning
df = df.drop_duplicates()     # remove duplicate rows
df = df.dropna()              # remove missing values

# Data Aggregation
avg_marks = df["Marks"].mean()
total_marks = df["Marks"].sum()

print("Cleaned Dataset:")
print(df)

print("Average Marks:", avg_marks)
print("Total Marks:", total_marks)

# Output
# Cleaned Dataset:
#     Name  Marks
# 0   Asha     85
# 1   Ravi     78
# 3  Kiran     90

# Average Marks: 84.33
# Total Marks: 253

==================== WEEK – 4 ====================
# Data Visualization with Matplotlib and Seaborn
# Both Matplotlib and Seaborn are libraries used for data visualization in Python.

# 1. Matplotlib
# Matplotlib is a basic plotting library used to create graphs and charts such as line charts, bar charts, histograms, and scatter plots.

# Example
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

plt.plot(x, y)
plt.title("Simple Line Graph")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()

# 2. Seaborn
# Seaborn is built on top of Matplotlib and is used for advanced statistical visualizations with better design and appearance.
# Example
import seaborn as sns
import matplotlib.pyplot as plt

data = [10, 20, 20, 30, 40, 50]

sns.histplot(data)

plt.show()

# Example Dataset
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Kiran", "Meena"],
    "Marks": [85, 78, 90, 88],
    "StudyHours": [5, 4, 6, 5]
}

df = pd.DataFrame(data)
----------------------------------
# Create visualizations for dataset analysis.
#1. Bar Chart (Marks Comparison)
import matplotlib.pyplot as plt

plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()

# 2. Line Chart (Trend Analysis)
plt.plot(df["Name"], df["Marks"])
plt.title("Marks Trend")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 3. Scatter Plot (Relationship Between Variables)
plt.scatter(df["StudyHours"], df["Marks"])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()

# 4. Histogram using Seaborn
import seaborn as sns

sns.histplot(df["Marks"])
plt.title("Marks Distribution")

plt.show()

# Example: Simple Dashboard for Dataset Analysis
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset
data = {
    "StudyHours": [2, 3, 4, 5, 6, 7],
    "Marks": [50, 55, 65, 70, 80, 90],
    "SleepHours": [7, 6, 7, 8, 6, 7]
}

df = pd.DataFrame(data)
# Client Project: Create a dashboard for visualizing relationships between features in a dataset (e.g., scatter plots, histograms).
# Create dashboard layout
plt.figure(figsize=(10,6))

# Scatter plot: Study Hours vs Marks
plt.subplot(2,2,1)
sns.scatterplot(x="StudyHours", y="Marks", data=df)
plt.title("Study Hours vs Marks")

# Line chart
plt.subplot(2,2,2)
plt.plot(df["StudyHours"], df["Marks"])
plt.title("Marks Trend")

# Histogram
plt.subplot(2,2,3)
sns.histplot(df["Marks"])
plt.title("Marks Distribution")

# Heatmap (relationship between features)
plt.subplot(2,2,4)
sns.heatmap(df.corr(), annot=True)
plt.title("Feature Correlation")

plt.tight_layout()
plt.show()
