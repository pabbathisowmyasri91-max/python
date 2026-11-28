# d = {1: "A", 2: "B"}
# print(d[1])



# d = {1: "A", 2: "B"}
# d["roll3"] = "c"
# print(d)

#problem1

# l = [10,20,30,40,50]
# sum = 0
# for i in l:
#     sum = sum + i

# print(sum)

# #problem2
# l = [10,20,30,40,50]

# sum = 0
# length = len(l)
# for i in range(0,length):
#     sum = sum + l[i]
    
# print(sum)


# #problem3
# l = [10,20,30,40,50]

# sum = 0

# i = 0
# length = len(l)
# while i <length:
#     sum = sum + l[i]
#     i += 1
# print(sum)

# list comprehension:
#problem1

# l = [15,2,7,6,25]
# l.sort()

# max = l[0]
# mini = l[0]

# for i in l:
#     if i >max:
#         max = i
#     if i<mini:
#         mini = i

# print(l[-1],l[0])

# #problem2:

# #10,20,30,20,40,10,50 

# inp = input().split(",")

# l = [int(item) for item in inp]

# # remove duplicate and create a new list:

# newL =[]

# #iterate over all the elements:
# for i in l:
#     if i in newL:
#         continue
#     else:
#         newL.append(i)
# print(newL)

# #simple way:
# inp = input().split(",")


# l = [int(a) for a in inp]

# s = set(l)
# newL = list(s)
# print(newL)

#problem3:

# #1,2,3,4,2,5,2,6,7

# l = [int(item) for item in input().split(",")]
# n = int(input())

# count = 0

# for i in l:
#     if i==n:
#         count+=1

# print(f"number of 2 ={count}")

#simple way:
#1,2,3,4,2,5,2,6,7

# l = [int(item) for item in input().split(",")]
# n = int(input())

# c = l.count(n)
# print(f"number of 2 ={c}")

# accessing elements:
# l =[2,3,4,5,67,3,5,"hellow world"]

# print(l)
# print(l[0])
# print(l[-2])


#slicing lists:

# l =[1,2,3,4,5,6]

# # a = l[0:3]
# # print(a)


# a = l[:3]
# print(a)


# a = l[:]
# print(a)

#modifing lists:

# l =[1,2,3,4,5]

# l[1] = 10
# print(l)

# Append:

# l =[1,2,3,4]
# l.append(5)
# print(l)

#insert:

# l =[1,2,3,4]
# l.insert(0,5)
# print(l) 


l =["apple", "banana", "mango", "grapes", "orange"]
l.insert(1, "kiwi")
print(l)



