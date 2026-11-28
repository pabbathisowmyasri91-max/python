
# # finding the sum of two numbers:

# a = int(input())
# b = int(input())

# def add(a,b):
#     print(a+b)
# add(a,b)



# # find the area of a circle:
# def area(r =1):
#     areacircle = 3.14*r*r
#     return areacircle
# radius = 2
# a = area(radius)

# print(a)

# # solving quadratic equation:
# # a,b,c
# def calculateroots(a,b,c):
#     root1 = 0
#     root2 = 0 

#     d = (b**2) - 4*a*c
#     root1 = (-b +(d**(0.5)))/2*a
#     root2 = (-b +(d**(0.5)))/2*a
#     print(f"root:({root1},{root2})")


# x = int(input("give a: "))
# y = int(input("give b: "))
# z = int(input("give c: "))


# calculateroots(x,y,z)




# sawp the value of two variables without using a temp veriable:

def swap(a,b):
    b = b+a
    a = b-a
    b = b-a
    print(f" value of a is:{a}")
    print(f"value of b is :{b}")

swap(5,10)
swap(10,5)
swap(20,30)
