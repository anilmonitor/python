#Chapter 3 --> List and tuple
"""
#list
students = ["Anil", "Rahil", 32, 45.3, "Sona"]

print(students) 

print(students[1]) # rahul
print(type(students))


#replacing any name 
students[1]  = "pankaj"
print(students[1]) #pankaj 
print(students)
"""

"""
# List Slicing
students = ["Anil", "Sona", "Durga", "Anurag"]

new = students[0:2] # Anil and Sona will anwers --> ending index not included
print(new)
print(students)

#more examples
print(students[0:]) #anil to anuraj will will printed
print(students[:3]) #anil to durga
print(students[1:len(students)]) #Sona to last printed

#negative list slicing 
print(students[-3:-1]) # Durga and sona will be printed
print(students[-4:]) # Anil to last
"""

"""
#List mothods
# 1. list.append  --> add new element
list = [1,2,3]
new = list.append(7) # it return none
print(new) # it return none
print(list)
"""

"""
# 2.) list.sort() --> arrange numinator to deniminator
list = [1,4,3,6,5,2]
ok = list.sort() # it return none
print(ok)# it return none
print(list) 
"""

"""
# 3.) list.sort(reverse=True)  --> sort and arrange denominator to numinator
list = [1,4,3,6,5,2]
bye = list.sort(reverse= True) #it return none
print(bye) #it return none
print(list)
"""

"""
# 4.) list.reverse() --> it reveser the original list
list = [1,4,3,6,5,2]
how = list.reverse() #it return none
print(how) #it return none
print(list)
"""

"""
# 5.) list.insert(index, element) --> we can inset any element to a particular index
list = [1,2,3,5,6]
kyu = list.insert(3,4) #it return none
print(kyu) #it return none
print(list) 
"""

"""
# 6.) list.remove(1) --> it remove a passed argument elemet from the list 
list = [1,4,3,1,6,5,1]
hey = list.remove(1) #it return none
print(hey) #it return none
print(list)
"""

"""
# 7.) list.pop(index) --> it remove a particular element from the list
list = [1,2,3,4,5,6,7]
store = list.pop(3) #index no. 3 will be delete and it return back 4 which was stored at index no. 3
print(store) #it retun value back
print(list)
"""
"""
# Tuple slicing --> we can use all list slicing here also
tup = (1,3,4,5,6,7,8)
print(tup[0:3])
print(tup[1:4])
print(tup[:5])
print(tup[3:len(tup)])
"""

"""
# Methods in Tubple 
# 1.) tup.index(element) --> Is k maddat se hAM JAN sakte  h ki argument pass kiya huwa element kon 
# sa index pe exist karta hain. (it check first occurance)
tup = (1,2,3,4,1,4,1,3,4,5,5)
ok = tup.index(4) # retun 
print(ok)
"""

"""
# 2.) tup.count(element) --> we can find how much time an element is wriiten in this tuple 
tup = (1,2,3,4,1,4,1,3,4,5,5)
bye = tup.count(5) #it return
print(bye) #5 exist 2 time in tuple
"""

"""
# Praction Q1 -- write a progam to ask the user to enter names of their 3 favorite movies & store them in a list.
list = []
temp = input("Enter fav1 movie: ")
list.append(temp)
temp = input("Enter fav2 movie: ")
list.append(temp)
temp = input("Enter fav3: ")
list.append(temp)
print(list)
"""

"""
#similarly add fav movie using Tuple
movie =()
m1 = input("Enter fav1: ")
m2 = input("Enter fav2: ")
m3 = input("enter fav3: ")
movie = (m1, m2, m3)
print(movie)
print(type(movie))
"""

"""
# WAP to check if a list contains a palindrome of elements. (Hint: use copy( ) method
# palidrome ==> (1,2,3,2,1), (a,b,c,b,a)

pal = ["a", "b", "c", "b", "a"]
new = pal.copy()
new.reverse()
if (pal == new):
    print("palidrome")
else:
    print("itz not a palidrome number")    
"""


# Q3 --> WAP to count the number of students with the “A” grade in the following tuple
TUPLE =("C", "D", "A","A", "B", "B", "A")
total = TUPLE.count("A")
print(total)

# Q4 Store the above value in a list and sort it from A to D
Grades  =["C", "D", "A","A", "B", "B", "A"]
Grades.sort()
print(Grades)


# Chapter 3 ENDED









