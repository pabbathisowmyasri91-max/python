# string indexing
str = "PYTHON"

print(str[0])
print(str[2])
print(str[-1])

s = 'hello sowmya'
print(s[0])
print(s[10])
print(s[-11])
print(s[-4])


# string slicing

s = 'hello hemalatha'
print(s[1:4])
print(s[10:-11])
print (s[-11:-4])
print(s[:10])
print(s[2:])
print(s[:-1])
print(s[::2])
print(s[1::2])
print(s[::-1])


# string concatenation:

first_name = "srija"
last_name = "pabbathi"
full_name = first_name + " " + last_name
print(full_name)

#string length:

string1 = "i am sowmya"
print(len(string1))

string2 = "i enjoy coding"
print(len(string2))

string3 = "my sister is a data analyst"
print(len(string3))

string4 = "abcdefghijklmnopqrstuvwxyz"
print(len(string4))

string5 = "Explore a different approach without losing the original context"
print(len(string5))


# string formating:
name = "sowmya"
age = 25

#using the % operator for string formation (old style):

print("my name is %s and im %d years old." % (name, age)) 

# using the .format operator for string formatting:

print("my name is {} and im {} years old." .format(name, age))

# using the f string operator for string formatting:

print(f"my name is {name} and im {age} years old.")




#Escape sequency:



print('sowmya\'s mother')
print("sowmya\"s mother")
print("sowmya is feeling sick\nshe comes to the class little late")
print("sowmya is 1/2 an hour late, she will be attending the class tomorrow")