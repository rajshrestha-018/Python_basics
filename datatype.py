#Complex Datatypes: LIST, TUPLES, SETS, DICTIONARY
#LIST-MUTABLE(can be changed or modified )

marks=[20,30,40,50,60]
# print(marks)

# #indexing
# print(marks[0])
# print(marks[-1]) # here -1 => last element
# print(marks[-2]) # here -2 => secondlast element

# #SLICING a lsit - list(st:end)
# print(marks[0:3]) # here 0 => start index, 3 => end index
# print(marks[-3: ])

# for score in marks: #to print one by one element of list``
#     print(score)

# marks.append(70) #to add an element at the end of list
# print(marks) 

# marks.insert(0,5) #to add an element at a specific index
# print(marks) 

# print(40 in marks) #to check if an element is present in the list or not 

#Tuple- IMMUTABLE (cannot be changed or modified)

# marks=(20,30,40,50,60,30,70,30)
# # print(marks, type(marks))

# print(marks.count(30))
# print(marks.index(40 ))

#SETS => unique items collection

# marks={20,30,40,50,60,30,70,30}
# print(marks, type(marks)) 
# print(len(marks)) # => here 30 is repeated however it will not be counted twice

# for score in marks: #to print one by one element of set
#     print(score)


#DICTIONARY => key-value pair -MUTABLE

marks = {'Maths':20, 'Science':30, 'English':40, 'Nepali':50}
# print(marks, type(marks))

# print(marks['Science']) #to access value of a key
# marks['Physics']=35

# print(marks['Physics']) #to add a new key-value pair

for course in marks:
    print(course, marks[course]) #to print key-value pair one by one