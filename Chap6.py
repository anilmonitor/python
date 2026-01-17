#Chapter 6 --> Function and Recursion 
#Function

"""
def sum(a,b):
    sum = a+b
    print(sum)
    return sum

sum(2,5)  #we will get sum = 7
sum(5,5)  #we will get sum = 10
sum(10,5)  #we will get sum = 15
sum(20,80)  #we will get sum  = 100

# OR 
def add(a,b,c,d):
    return a+b+c+d
summ = add(10,10,10,20)
print(summ)
"""

"""
#lets make a function to multiply three number
def multi(a,b,c):
    product = a*b*c
    print(product)
    return product
multi(2,3,3)
"""

"""
#lets make a function to print hello world
def print_hello():
    print("Hello World")

print_hello()  #calling function
output = print_hello() #returnig to output
print(output) #we will get NONE Becoz it retun none
"""

"""
# let's make a function to print average of 3 number
def avg_3(a,b,c):
    sum = a+b+c
    avg = sum/3
    return avg

out = avg_3(10,10,10)
print(out)

# OR 
def avg_3(a,b,c):
    sum = a+b+c
    avg = sum/3
    print(avg)

avg_3(50,22,89)
"""

"""
#Default paramter 
def add(a=40,b=10):
    sum = a+b
    print(sum)
    return sum

add() #we will get 50
add(100,30) #we will get 130
add(5) #we will get 15

# OR 
def addition(a,b,c=50):
   add = a+b+c
   print(add)
   return add

addition(1,1) #we will get 52
addition(0,0) #we will get 50
"""

"""
# Practice Question 
# Q1.) Write a function to print the length of a list. (list is the parameter)
cities = ["Ambikapir", "delhi", "Noida", "Garhwa", "dubai", "Pune","Bangluru"]
Name = ("Anil", "Rahul", "neha")

def lennght_city(li): #li is anything
    print(len(li))

lennght_city(Name)
lennght_city(cities)
"""

"""
# Q2 --> WAF to print the elements of a list in a single line. ( list is the parameter)
cities = ["Ambikapir", "delhi", "Noida", "Garhwa", "dubai", "Pune","Bangluru"]
Name = ("Anil", "Rahul", "neha")

def list_all(lisst):    
    for list in lisst:
       print(list, end=" ")
   
list_all(Name)
list_all(cities)
"""


"""
# Q3 WAF to find the factorial of n. (n is the parameter)
def factoril(n):
    fact = 1
    i = 1
    while i<= n:
        fact = i*fact
        i += 1
        print(fact)

   
factoril(5) #output will be = 120


# same question using for loop 
def factor(n):
    fact = 1
    for multi in range(1, 1+n):
         fact = multi*fact
    print(fact)    

factor(5) #output will be 120
"""


"""
# Q4.) Write a program to calculte USD to INR
n = int(input("Enter the valur of n: "))
def converter(n):
    INR = 84              #1$ = 84
    calculated = 1
    calculated = n*INR 
    print(n, "dollar is:", calculated)

converter(n)
"""



# Home work problem -->WAF to print even as string if the entrerd number is even else odd as string.
n = int(input("Enter the value of n: "))
def calculator(n):
    if n%2 == 0:
        print("You entered EVEN: ", n)
    else:
        print("You entered ODD", n)    
calculator(n)


#Recursion
# def show(n):
#     if n ==3:
#         return
#     print(n)
#     show(n+1)
#     print("End")
# show(1)


