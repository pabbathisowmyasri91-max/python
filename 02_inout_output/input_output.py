# input statement:



# Example 9: formating output using f-string:
x,y = input("enter name and age:").split(",")
print(f"name:{x}, age:{y} years")


# Example 8: comparison operators:
a = int(input("enter a value: "))
b = int(input("enter b value:"))
print(a>b, a<b, a==b, a!=b, a>=b, a<=b, sep=",")

# Example 7: arithmetic operations:
10,5
x,y = input("Enter a and b values: ").split(",")
a = int(x)
b = int(y)
print("Addition:",a+b,"Subtraction:",a-b,"Multiplication:",a*b,"Division:",a/b)

# Example 6: End parameter in output:
n = int(input('enter n:'))
print("countdown:5 4 3 2 1", end = "blast off!")

# Example 5: specifying separator in output:
"john",25

inp = input("enter your name and age: ")
name, age = inp.split(",")

print("Name:",name,",Age",age, sep ="")

#Example 4: taking multiple inputs in a single line:
a = input()
x,y,z = a.split(" ")
sum = int(x) + int(y) + int(z)
print(sum)

# Example 3: float input and output:
pi = float(input("pi: "))
print("value of pi:",pi, sep="")


# Example 2: integer input and output:
num  = int(input("give value of num: "))
print("You entered:",num, sep="")

# example 1:string input and output:
name = input()
print("hello",name, sep=",",end="!")


# example : 
name = input()
print("hello",name, sep=",",end="!")


a = int(input("give a value: "))
b = int(input("give b value: "))
print(a,b, sep="hello world")


name = input("enter your name: ")
age =int(input("enter your age: "))

print("hello," + name + "! you are", age, "years old.")