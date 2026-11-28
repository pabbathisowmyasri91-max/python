# #vowel counter:

# s = input()
# c = s.lower()

# a = c.count("a")
# e = c.count("e")
# i = c.count("i")
# o = c.count("o")
# u = c.count("u")
# print(f"number of vowels:{a+e+i+o+u}")


# # grade calculator:

# m = int(input("Enter marks in Mathematics: "))
# e = int(input("Enter marks in English: "))
# s = int(input("Enter marks in Science: "))

# total_marks = m + e + s
# average = total_marks / 3

# percentage = (total_marks/300)*100
# grade = ""
# if percentage >90 :
#     grade = "A"
# elif percentage >80 and percentage <=90:
#     grade = "B"
# elif percentage >70 and percentage <=80:
#     grade = "c"
# else:
#     grade = "P"
# print(f"total marks: {total_marks}\nAverage marks: {average} \nGrade: {grade}")

# # palindrome checker:

# s = input("give string:")
# reverse = s[::-1]
# if reverse == s:
#     print("its a palindrome.")
# else:
#     print("its not a palindrome.")

# # laargest of three numbers:
# a = input()

# x,y,z = a.split(",")

# num1 = int(x)
# num2 = int(y)
# num3 = int(z)
# great = 0
# if num1>num2:
#     if num1>num3:
#         great = num3
#     else:
#         great = num3
# elif num2> num1:
#     if num2 > num3:
#         great = num2
#     else:
#         great = num3
# elif num3 > num1:
#     if num3 > num2:
#         great = num3
#     else: 
#         great = num2
# print(great)

#leap year checker:

year = int(input())

leap = False

if year%100 == 0 and year%400 !=0:
    leap = False
elif year%4 == 0:
    leap = True
else:
    leap = False
print(leap)





