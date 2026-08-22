#  Print "Hello World"
print("hello world ")

# calculate area of rectangle
length = 5
width = 3   
area = length * width
print("Area of rectangle:", area)

# swap two numbers
a = 10
b = 20
print("Before swapping: a =", a, "b =", b)
a, b = b, a
print("After swapping: a =", a, "b =", b)

# find the largest number among three numbers

num1 = 10
num2 = 20
num3 = 15
if (num1 >= num2) and (num1 >= num3):
    largest = num1
elif (num2 >= num1) and (num2 >= num3):
    largest = num2  
else:
    largest = num3
print("The largest number is", largest)

# Revarse a String

string = "Hello"
reversed_string = string[::-1]
print("Reversed string:", reversed_string)

# check a palindrome
string = "madam"
if string == string[::-1]:
    print(string, "is a palindrome")
else:
    print(string, "is not a palindrome")

# Count vowels

string = "Hello"
vowels = "aeiouAEIOU"
count = 0
for char in string:
    if char in vowels:
        count += 1
print("Number of vowels in the string:", count)

# Find the word Frequency
string = "hello world hello"
words = string.split()
frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print("Word frequency in the string:", frequency)

# Remove spaces
string = "Hello World"
string_without_spaces = string.replace(" ", "")
print("String without spaces:", string_without_spaces)

