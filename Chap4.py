# Chapter 4 --> Dictionary and sets
"""
info = {
"name": "ANil Kumar",
"age": 21,
"Gender":  "Male",
"Topic": ("C", "C++", "Python"),
"Dost": ("Aman", "Abhijeet", "Vishal", "Vaishnavi"),
1 : "Raj bhai",
5.3: "Hello",
}

print(info)
print(type(info)) #dict
#Accesing any key:value in disctionary 
print(info["name"]) #Anil Kumar
print(info["Gender"]) #Male
print(info["Topic"]) #  "C", "C++", "Python"
"""

"""
#Assigning value OR changing value of any key:value
info["name"] = "Rahul"
print(info["name"])
"""

"""
# adding new key:vlaue in empty dictionary
inf1 = {

} 

inf1["Name"] = "Anil Kumar"
inf1["Usename"] = "@anilmonitor"
inf1["Age"] = 21
inf1["TOPIC"] = ["C++","R", "C++", "Python"]
print(inf1)
print("Details from inf1 Dictionary - username: ", inf1["Usename"], "Age is: ", inf1["Age"])
"""

"""
# Nested Dictionaries
student = {
"name": "Anil Kumar",
"Score": {
         "Chemistry": 55,
         "Maths": 67,
         "Bio":78,
},
"Age": 21,
"Gender": "Male",
}
print(student) # sara data print ho jayega

#Accesing maths and bio marks from student dictionaries
print("Maths: ", student["Score"]["Maths"])
print("Bio: ",student["Score"]["Bio"])
"""

"""
#let's change bio marks from score
student["Score"]["Bio"] = 999
print(student["Score"]["Bio"])
"""

"""
#let's add new English subjet to score dictionaries with marks 637
student["Score"]["English"] = 637
print("Marks of englis is: ", student["Score"]["English"]) # Marks of englis is: 637 will be printed
print(student) #printed all student dictionaries
"""


# Dictionarie methods
myDict = {

    "name": "Anil",
    "Age": 21,
    "Color ": ["Red", "Black", "White"],
    "Skilll": {
        "C": "C language",
        "C++": "C++ Language",
        "Python": "Python language",
    },
}

"""
# 1.) myDict.value()
print(myDict.keys()) #we can find all keys present in myDict name Dictionaries


print(list(myDict.keys())) #we have change data type from dict_keys to list 
print(tuple(myDict.keys())) #we have change data type from dict_keys to tuple
"""

"""
# We can know lenght of dictionary_keys/list/tuple 
print(len(list(myDict.keys()))) #lenght of myDict key = 4
print(len(myDict)) #length of myDist = 4
"""
"""
# 2.) myDict.value() 
print(myDict.values()) # all Values of myDict mil jayega
print(list(myDict.values())) #type casted to list
print(tuple(myDict.values())) #type casted to tuple
print(len(myDict.values())) #printing lenght of myDict values
"""

"""
# 3.) myDict.items() --> to access key:value pair of dictionaries
print(myDict.items()) 

#typcasting it into list or tuple
print(list(myDict.items())) #type casted to list
print(tuple(myDict.items())) #type casted to tuple
"""
"""
# we can also access single key:values using index
Val = list(myDict.items())
print(Val[0])
print(Val[3])
print(type(Val[3])) #we can also know their type
"""

"""
# 4.) myDict.get()
print("without get method: ", myDict["name"])
print("Using get method: ", myDict.get("name"))

print(myDict["name2"]) #error
print(myDict.get("name2"))
"""

"""
# 5.) myDict.Update()
myDict.update({"Name2": "Raja babu", "VILL": "Arangi"})

# or 

newDict = {
    "post": "Lagma",
    "PS": "Meral"
}
myDict.update(newDict)
print(myDict)
"""

"""
#sets in pthon 
nums = {1,2,2,4,8, 4.5, "anil"}
print(nums) #print all elements randomly
print(len(nums)) #6 after ignoring duplicates 

#Emty sets --> WE CAN create a empty set, list, tuple, dictionary also
empty_set = set()  #itz example of empty set
empty_list = []  #itz example of empty list
empty_tuple = ()  #itz example of empty tuple
empty_dictionary = {}  #itz example of empty dictionary

print(type(empty_set))
print(type(empty_list))
print(type(empty_tuple))
print(type(empty_dictionary))
"""


"""
# We can't add mutable things to sets 
colle1 = {1,2,3,4,"Anil", (1,2,3)} #it will be printe without error
colle2 = {1,2,3,4,"Anil", [1,2,3]} #it will give error becoz it has list and list in mutable and mutable things not accepted in set
print(colle1)
print(colle2)
"""

"""
#MEthods in set
# 1.) set.add(element) --> we can add an elemet
set1 = set()  #currently its empty
set1.add(1)
set1.add(2)
set1.add(5)
print(set1) #Now there is 3 element in set1 which is 1,2,5
"""

"""
# 2.) set.remove(element) --> we can remove an elemet
set1 = {1,2,3,4}
print(len(set1)) #itzz lenght is 4
set1.remove(3) #we have removd 3
print("Length of set1 is:", len(set1), set1) 
"""

"""
# 3.) set.clear() --> It clear the set and set become empty
set1 = {1,2,3,4,5}
print(len(set1)) # length set1 is 5
set1.clear() # Set1 become empty
print(len(set1)) # length set1 is 0
"""

"""
# 4.) set.pop(element) --> It pop a random value (remove a  random value)
set1 = {1,2,3,4,"anil"}
print(len(set1)) #lenght is 5
removed_element = set1.pop() #it has removed a random element
print(len(set1)) #it become 4 from 5

print(removed_element)
print(set1)
"""


"""
# 5.) set.union(set2) --> It combine 2 set and retun new
set1 = {1,2,3,4}
set2 = {5,6,7,8,9}

set3 = set1.union(set2) #set1 and set2 has combined and store to set3
print(set3)
"""

"""
# 6.) set.intersection(set2) --> It combine 2 sets comman value and return back
set1 = {1,2,3,4,5,2,2}
set2 = {2,3,5,7,9}
set3 = set1.intersection(set2) #set1 and set2 comman element stored in set3
print(set3)  # comman are 2,3,5
"""

"""
#Practice Question 
# Q1.)  Store following word meanings in a python dictionary :
# table : “a piece of furniture”, “list of facts & figures”
# cat : “a small animal”

word_meaning = {

"table":  ("“a piece of furniture”", "“list of facts & figures”"),
 "cat" : "“a small animal”"

}
print(type(word_meaning))
print(word_meaning)
"""

"""
# Q2 tell lenght of this set:- --> Full question in copy
set1 = {"Python", "java", "Python", "Javascript", "C++", "C++", "C", "Python"}
print("Classes required for all cources is:", len(set1))
"""


"""
# Q3 WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.
Result = {}

math = int(input("Enter marks of maths: "))
Result["math"] = math

english = int(input("Enter marks of maths: "))
Result["english"] = english

computer = int(input("Enter the marks of computer: "))
Result["computer"] = computer

print(Result)
print(type(Result))
"""

"""
# OR using update method
result = {}
x = int(input("Enter the marks of math: "))
result.update({"math":x})

y = int(input("Enter the marks of english: "))
result.update({"english":y})

z = int(input("Enter the marks of computer: "))
result.update({"computer":z})

print(result)
"""


# Q4) Figure out a way to store 9 & 9.0 as separate values in the set. (You can take help of built-in data types)
set1 = {
    ("int", 9),
    ("float", 9.0)
}
print(set1)


# Chapter 4 ENDED

