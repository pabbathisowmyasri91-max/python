# # print numbers from 1 to N:

# n = int(input("give n value"))
# i = 1
# while i <= n:
#     print(i)
#     i += 1




#calculate the sum of n natural numbers:

# n = int(input("give n value"))
# i = 1
# sum = 0
# while i <= n:
#     sum = i+sum
#     i +=1
#     print(sum)




# #print even numbers from 1 to N:
# n = int(input("give n value:"))
# i = 1
# while i <= n:
#     if i%2 == 0:
#         print(i)
#     i += 1


# while i <= n:
#     if  not (i%2 == 0):
#         i += 1
#         continue
# print(i)



# #multiplication table of a number:
# n = int(input("give n value:"))

# i = 1
# while i<=10:
#         print(f"{n} x {i} = {n*i}")
#         i+=1

# #method2 (using for loop):


# n = int(input("give n value:"))

# for i in range(1,11):
#         print(f"{n} x {i} = {n*i}")




# calculate the factorial of a number:

n = int(input("give n value; "))

factorial = 1
while n>0:
        factorial = factorial * n 
        n-=1
print(factorial)         

