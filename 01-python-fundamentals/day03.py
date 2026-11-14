# Operators 
# Arithmetic Operators
a = 10
b = 5
# Addition
print("Addition: a + b = ", a + b)

# Subtraction
print("Subtraction: a - b = ", a - b)

# Multiplication
print("Multiplication: a * b = ", a * b)

# Division
print("Division: a / b = ", a / b)

# Modulus
print("Modulus: a % b = ", a % b)

# Exponentiation
print("Exponentiation: a ** b = ", a ** b)

# Floor Division
print("Floor Division: a // b = ", a // b)

# Comparison Operators
# Equal to
print("Comparison Operators")
a = 10
b = 20
print("a ::: ",a , "b ::: ", b)   # False
print("a == b ::: ",a == b)   # False
print("a != b ::: ",a != b)   # True
print("a > b ::: ",a > b)    # False
print("a < b ::: ",a < b)    # True
print("a >= b ::: ",a >= 10)  # True
print("a <= b ::: ",b <= 20)  # True

# Assignment Operators/
print("Assignment operators")
x = 10

x += 5   # 15
x -= 2   # 13
x *= 2   # 26
x /= 2   # 13.0

# Logical Operators
print("Logical Operators")
age = 25
salary = 60000

print(age > 18 and salary > 50000)   # True
print(age < 18 or salary > 50000)    # True
print(not(age > 18))                 # False


# challenges for day 04

a = [1,2,3]
b = a
c = [1,2,3]

print(a is b)
print(a is c)
print(a == c)
print(a is not c)

x = 10
x += 10
print(x)
x -=5
print(x)
x *= 2
print(x)
x = 8 / 3
print("x/3",x)

x = x // 4 
print("x//4",x)

x %= 4
print(x)
x **= 2
print(x)

print(True or False)

numbers = [1, 2, 3, 4, 5]
print(numbers)
print(4 in numbers)
print(6 in numbers)
print(6 not in numbers)