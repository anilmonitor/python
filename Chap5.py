# Chapter 5 --> Loop

"""
# While loop 
i = 1
while i<=5:
    print(i, "Hello World")
    i += 1  
print("Loop inded")    

# do same in reveser
i = 5
while i>=1:
    print(i, "Hellow DUNIYA")
    i = i-1
print("LOOP is ENDED")    
"""

"""
# Practice Question 
# Q1 print num 1 to 100
i = 1
while i<=100:
    print(i)
    i +=1

# Q2 print num 100 to 1
i = 100
while i>=1:
    print(i)    
    i = i-1
"""

"""
# Q3 Ask user to print multiplication table of n numuber?
num = int(input("Enter the value of n: "))
i = num
while i<= num*10:
    print(i)
    i = i+num
""" 


""" 
# Q4  print the following element using loop
num = [1,4,9,16,25,36,49,64,81,100]
print(num[:len(num)])

i = 0
while i< num[len (num)-1]:
    print(num[i])
    i += 1
""" 

""" 
# Q5 Search for a number x in this tuple using loop:
x = (1, 4, 9, 16, 25, 36, 49, 64, 81,100)
ask = int(input("Enter the value of x: "))
i = 0
while i< len(x):
    if (ask == x[i]):
       print("Yes, Available, At inx no.", i)
       break
    else:
        print(i, "Finding...")  
    i +=1
print("Loop is ended")
""" 

""" 
#Break and continue in PY
# 1.) Break --> ham chahte h 5 k bad loop ruk jaye to break laga denge
i = 1
while i<=8:
    if(i > 5):
        break
    print(i)   
    i += 1
""" 

"""
# 2.) Continue --> ham chahte h 6,7 skip ho jaye print hona
i = 1
while i<=10:
    if (i == 6):
        i += 2 #it will skip 6,7
        continue
    print(i)
    i += 1

# Q WAP to print 1 to 20 and skip odd number using continue keyword
i = 1
while i<= 20:
    if (i%2 != 0):
        i += 1
        continue
    print(i)
    i +=1
"""


"""
# for loop in PY
nums = [1,2,3,4,5,6,7]
phals = ("PineApple", "SEW", "Angur", "Oragnge", "Litchi")
for num in nums:
    print(num)

for phal in phals:
    print(phal)
"""
"""
chars = "anilmonitor"
for char in chars:
    print(char)
"""

"""
# In this way we do same things in while loop.
i = 0
while i< len(phals):
    print(i, phals[i])
    i +=1
"""

"""
# for loop with else 
name = "anilkumar"
for char in name:
    if(char == "i"):
        print("i is Found")
        break #if we remove break then only hamara else execute hoga nhi to nahi hoga.
    print(char)
else:
    print("Loop is ended")
"""

"""
# Practice Question 
# 1.) Print the elements of the following list using for loop:
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
for num in nums:
    print(num)
"""

"""
# 2.) Search for a number x in this tuple using for loop:
tuple = (1, 4, 9, 16, 25, 36, 49, 64, 81,100, 49)
x = int(input("Enter the value of x: "))

i = 0 # this is just to count index (its not compulsory to write here)
for num in tuple:
    if(x == num):
        print("X is found at index number:", i)
        break #I want only to find first occurance element
    i += 1
"""

#range(start?,Stop, Setp?)

"""
# I want to print 1 to 5
i = range(1, 6) #range(start, stop)
for element in i:
    print(element)

# OR
for el in range(1, 6):
    print(el)
"""


"""
for el in range(6):  #range(start)
    print(el)
"""

"""
for el in range(1, 10, 2):  #range(start, stop, range)
    print(el)
"""
"""
# let's print table of 2
table = range(2, 21, 2)
for tab in table:
    print(tab)
"""

# Practice Question 
"""
# 1.) Print form 1 to 100 using for and range()
el = range(1,101)
for element in el:
    print(element)
"""

"""
# 2.) Print form 100 to 1 using for and range()
for el in range(100, 0, -1):
    print(el)
"""

"""
#  3.) Print multiplication table of n using for and range()
n = int(input("Enter the value of n: "))
el = range(1, 11)
for i in el:
    print(i*n)
"""

"""
#pass statement
for el in range(1,5):
    #empty we will get Error
    
print("Hey buddy")
"""

"""
for el in range(1,5):
    pass
print("hey buddy")
"""

"""
# We can also use this in if eles 
if 5>3:
    pass
"""


"""
# Practice Question 
# 1.) WAP to find the sum of first n numbers. (using for loop) like 1 to 5 ka sum: 
num = int(input("Enter the value of n: "))

sum = 0
for el in range(1, num+1):
    sum = sum+el
print(sum)
"""


"""
# 2.) WAP to find the factorial of first n numbers. (using for) 3! --> 1*2*3 = 6
num = int(input("Enter the valur of n: "))

fact = 1
for el in range(1, num+1):
    fact = fact*el
   
print(fact)    
"""

# Chapter 5 ENDED

