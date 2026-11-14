# 1 – Python Fundamentals

## Learn

- Variables
- Strings
- Numbers
- Lists
- Tuples
- Dictionaries
- Sets
- Functions
- Loops
- Classes
- Exception Handling
- File Handling

---

## Functions

A function is a reusable block of code that performs a specific task.

Why use functions?

- Reuse code
- Make programs easier to read
- Break a big problem into small parts
- Avoid repeating code

### Syntax

```python
def function_name(parameters):
    # code to be executed
    return value
```

### Example 1: Simple function

```python
def greet(name):
    print("Hello, " + name)


greet("Alice")
greet("Bob")
```

### Example 2: Function with return value

```python
def add(a, b):
    return a + b


result = add(5, 3)
print(result)
```

### Example 3: Function with default parameter

```python
def area_of_rectangle(length, width=2):
    return length * width


print(area_of_rectangle(5))
print(area_of_rectangle(5, 4))
```

### Example 4: Function to check even/odd

```python
def is_even(number):
    if number % 2 == 0:
        return True
    return False


print(is_even(10))
print(is_even(7))
```

### Example 5: Function with multiple values

```python
def student_info(name, age, city):
    return {
        "name": name,
        "age": age,
        "city": city,
    }


student = student_info("Rahul", 20, "Delhi")
print(student)
```

### Practice Exercises

1. Write a function called `square` that returns the square of a number.
2. Write a function called `sum_numbers` that adds 3 numbers.
3. Write a function called `check_pass` that returns `"Pass"` if marks are greater than or equal to 40, otherwise `"Fail"`.
4. Write a function called `greet_user` that accepts a name and prints `"Welcome, <name>!"`.
5. Write a function called `multiply` that accepts two numbers and returns their product.

### Mini Practice

```python
def square(num):
    return num * num


def check_pass(marks):
    if marks >= 40:
        return "Pass"
    return "Fail"


print(square(6))
print(check_pass(75))
print(check_pass(35))
```

### Homework

Create a small Python program using functions to:

- Add a student
- Search a student
- Delete a student
- Update a student
- Save students in a list or JSON file

This will help you understand how functions are used in real projects.

---

## Assignment 1

Create:

```python
Student Management System
```

Features:

- Add Student
- Delete Student
- Search Student
- Update Student
- Save to JSON

---
