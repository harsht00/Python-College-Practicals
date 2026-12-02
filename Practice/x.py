# list = [1,2,3,4,5]
# total = sum(list)
# avg = total // len(list)

# print(total)
# print(avg)


# list = [1,2,3,4,5]
# list.append(6)
# list.extend([7,8,9])
# print(list)
# print("Length:",len(list))

# list = [2,4,6,8,1,3,5,7,9,10]
# even = []
# odd = []

# for x in list:
#     if x % 2 == 0:
#         even.append(x)
#     else:
#         odd.append(x)

# print("Even:",even)
# print("Odd:", odd)

# a = [10,25,5,40,30]

# largest = a[0]
# second = a[0]
# for x in a:
#     if x > largest:
#         second = largest
#         largest = x
#     elif x > second and x != largest:
#         second = x

# print("second largets =",second)        
        
# student = ("Harsh", 21, "MCA")

# name, age, course = student

# print("Name:", name)
# print("Age:", age)
# print("Course:", course)]

# student = {
#     "name" : "Harsh",
#     "age" : 21,
#     "course" : "MCA",
    
# }
# student1 = {
#     "name" : "Yash",
#     "age" : 21,
#     "course" : "MCA",
    
# }

# print(student)
# print(student1)

# names = ["harsh" , "yash", "sachin", "saurabh", "pratik","Om","Utkarsh"]

# # n = [n for n in names if len(n)>5]
# n = [n for n in names if n.lower().startswith("a") or n.lower().startswith("e") or n.lower().startswith("i") or n.lower().startswith("o") or n.lower().startswith("u")]

# print (n)

# covert list of strings into lowercase and sort them in ascending order
# names = ["harsh" , "yash", "sachin", "saurabh", "pratik","Om","Utkarsh"]
# names = [name.lower() for name in names]
# print(sorted(names))

# count word frequency in a list of strings handle duplicates and store the name in dictionary with their frequency

# names = ["Harsh" , "Yash", "Sachin", "Harsh", "Pratik", "Yash"]



# frequency = {}
# for name in names:
#     name_lower = name.lower()
#     if name_lower in frequency:
#         frequency[name_lower] += 1
#     else:
#         frequency[name_lower] = 1

# print(frequency)

