import sys

print(sys.version)

if 5 > 2:
    print ("Stimmt!")

x = 5
age = 63

# Das ist ein Kommentar

if x > 3:
    print ("immer noch richtig")

print ("Moin", end = " ")
print ("Stephan")

print ("4 * 5 =", 4 * 5)
print ("I am", age, "years old")

"""
ein
mehrzeiliger Kommentar
"""

x = str (5)
y = int (5)
z = float (5)

print (x, y, z)
print ("x is of Type", type (x))
print ("y is of Type", type (y))
print ("z is of Type", type (z))

x = "Orange", "Bannana", "Apple"
# print (x, y, z)
print ("x is of Type", type (x))

x = y = z = "Value"
print (x, y, z)

fruits = ["Orange", "Banana", "Apple"]
x, y, z = fruits
print (x, y, z)
print (fruits)
print (type (fruits))

x = "awsome"
def myfunc():
    x = "fantastic"
    print ("Python is " + x)
myfunc()
print ("Python is " + x)


x = complex(1j)
print (x, type (x))


# Create an integer
x = int(1)
# Convert to float
a = float(x)
# Convert to string
b = str(x)
# Print values
print(a)
print(b)

x = 'Welcome'
print(x[3:5])

b = "Hello, World!"
print(b[2:5])

"""
Decimal numbers and their binary values:
0 = 0000000000000000
1 = 0000000000000001
2 = 0000000000000010
3 = 0000000000000011
4 = 0000000000000100
5 = 0000000000000101
6 = 0000000000000110
7 = 0000000000000111
"""


"""
0000000000000011
1111 1111 1111 1100
"""


fruits = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(fruits[2:5])

import numpy as np
numbers = np.array([1, 2, 3, 4, 5])
print(numbers[1:4])

# student_name = input("Enter your name: ")
#print("Hello, " + student_name)62


# TODO: ask for age, convert it, calculate age in 5 years, and print the result
# age = input("Enter your age: ")
# age = int(age)
# future_age = age + 5
# print (future_age)
# Use modulus to check if this number is even or odd
number = 17
print(number % 2)
if (number %2 == 0):
    print ("Number is even")
else:
    print ("Number is odd")