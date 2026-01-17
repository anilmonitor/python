# chapter 2 --> Input outout variables and data type

print("Hello world")
print("My name is Anil")
print("My Hometown is in Garhwa","My aim to do sleep whole day.")
print(23) #My age is 23
print(20+30) #50


#variables
name = "Anil"
age = 23
price = 22.35
vote = True
a = None


#we can know type of above varible's data
print(type(name))  # string
print(type(age))   # integer (int)
print(type(price))   # float 
print(type(vote))   #bool (boolean)
print(type(a))       # Nonetype


#sum <---
a = 10
b = 40
sum = (a+b)
print("Sum of a and b is: ", sum)


# This is single line comment

"""
This is 
Multi line comment
okay!!
"""
 
 # Arithmetic operator
a = 5
b = 2
print("This is add: ", a+b)
print("This is subt: ",a-b)
print("This is multiply: ",a*b)
print("This is a divide b: ", a/b) #divide
print("This is remainder: ", a%b) #remainder
print("This is a^b: ", a**b) #a^b power

# Relational operator
print(a>b) #true
print(a<b) #false
print(4==4) #true
print(3>=2) #true

#Assignement operator
c = a
print(c)

c+=5
print(c)
c-=9
print(c)
print(c+15)
print(c)



"""
# Logical operator
a = 10
b = 5

print(not True) #false --> NOT Operator
print(not False) #True

print(True and False) #false
print(True or False) #true """


# Type Conversion 
# Conversion
a = 5
b = 2.245

sum = a+b
print(sum)


"""
#  type casting
a = "2"
b = 2.245
sum = (a+b)
print(a+b) #error due to string   

 

a = int("2")
b = 2.245
print(type(a))
sum  = a+b
print(sum)

x = 23.45
x = str(x)
print(type(x))
"""

# Input in Python 
# name = input("Enter your Name: ")
# print("Hellow MR.",name,"Welcome!!")
# print(type(name))


"""
age = int(input("Enter your age: "))
print("My age is:", age)
print(type(age))

pie = float(input("Enter value of pie: "))
print("Valueo of pie is:", pie)
print(type(pie))
"""

"""
# Practice Question 
name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your Marks: "))
print("Hello MR.",name, "Your age is ",age, "You got", marks )
"""


"""
# Q1 --> Write a Program to input 2 numbers & print their sum
num1 = int(input("Enter first number: "))
num2 = int(input("Enter 2nd number: "))
sum = num1 + num2
print("Sum of", num1, "and", num2, "is:", sum) #sum is 9
"""

"""
# Q2 -->  write a program to input side of a square & Print its area
side = int(input("Enter a side: "))
solve = side*side
print(solve)
"""


"""
# Q3 Write a program to input 2 floating point numbers & print their average.
num1 = float(input("Enter 1st num: "))
num2 = float(input("Enter 2nd num: "))
sum = (num1+num2) / 2
print(sum)
"""

# Q4 Write a program to input 2 int numbers, a and b.
# Print True if a is greater than or equal to b. If not print False

a = int(input("Enter a: "))
b = int(input("Enter b: "))
print((a>=b))