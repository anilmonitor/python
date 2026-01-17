# Chapter 2 --> String and conditional statement 
#Concatination 
"""
name = "My name is Anil"
age = "My age is 21"
print(name +" "+ age)
"""

"""
#space sequance ==> next line me jane k liye
name1 = "He is a man. \nI love me" #\n next line
print(name1)
name2 = "He is a man. \tI love me" #\t tab space
print(name2)
"""

"""
#Lenght is py
Name = "Ami Mojolika"
print("Lenght of Name is: ",len(Name))
"""

"""
e
name = "Anil Kumar"
print(name[0])
print(name[6])
"""

"""
# Slicing in py
name = "Anil kumar"
print(name[0:4]) #Anil
print(name[5:10]) #kumar
print(name[5:]) #kumar
print(name[:10]) #Anil Kumar
print(name[2: len(name)]) #il kumar
"""

"""
# Slicing Negative Index  --> we can also do slicing index in negative way.
name = "Apple"
print(name[-3:-1]) #ap
print(name[-5:-2]) #App
"""

"""
#String function
# 1.) endswith() --> if match then true else false
name = "Aditya kumar 6th class"
print(name.endswith("ass")) #true
print(name.endswith("cla")) #false
"""

"""
# 2.) capitalize() --> Make first char Capital
name = "i love me"
print(name.capitalize()) # I love me
print(name) # i love me (NOT changed to Original string)
name = name.capitalize()
print(name) # I love me (Now changed to original string)
"""

"""
# 3.) replace(old, new)
name = "my jem is Code"
print(name.replace("jem", "Aim") ) # made new string
print(name) #not changed to original string
name = name.replace("jem", "Aim") #chnaged to original string
print(name)
"""

"""
#4.) find(word)
name = "My name is Anil, my age is 21, my marks is 84.2"
print(name.find("is")) #8 index
print(name.find("Sona")) #-1 means --> Sona word not exist in the string 
"""

"""
# 5.) count --> count the occurrence of sub string in string
name = "I am anil, I am mad, I am loop"
print(name.count("am")) #3 times count available in name variable 
"""

"""
# Q1 Write a prgam to take name input from user and print it's length
name = input("Enter your name: ")
print(name, "--> and its length is", len(name))
"""

"""
# Q2 write a program to find occurance of $ in program 
name = "My name is Anil and its $ is here is a second $ symbol"
print(name.count("$")) # 2 times occor in name variable
"""

"""
# Conditional Statements if-elif-else
light = "green"
if(light == "red"):
    print("Stop!!")
elif(light == "yellow"):
    print("Be ready")
elif(light == "green"):    
    print("Go!")
else:
    print("Light is broken")    
"""

"""
# Prcatice Question --> student grade based on their marks
marks =89
if(marks >= 90):
    print("PASS -- A")
elif((marks<90) and (marks>=80)):
    print("PASS -- 'B'")  
elif(marks<80 and marks>=70):
    print("PASS -- 'C'")
elif(marks<70):
    print("PASS -- 'D'")   
"""

"""
# Nested if-elif - else
age = int(input("Enter your age: "))
if(age >= 18):
   if(age>80):
       print("AgeUP! Can't drive")
   else:
       print("You can drive!!")

else:
    print("Sorry! you are not eligible")   
"""

"""
#  Q1 --> Write a program to check number enter by user is odd or even
num = int(input("Enter your num: "))

if(num%2 == 0):
    print("Even")
else:
    print("Odd")    
"""

"""
# Q2 --> Write a program to find gratest of three numbers
a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))
if(a>b):
    print("A is Greatest")
elif(b>c):
    print("B is Greatest")
elif(c>a):
    print("C is Gteatest", c)
"""     


"""
# Q3 --> Write a program to check if a number is multiple of 7 or not 
num = int(input("Enter your number: "))

if((num%7) == 0):
    print("Yeah!! its multiple of 7")
else:
    print("Not multiple of 7")    
"""    