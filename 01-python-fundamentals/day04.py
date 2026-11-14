# Functions 

def greet1(name):
    print("Hello ",  name);

greet1("Alice")
greet1("Bob")

# return functions
def add(a, b):
    return a + b

result = add(3, 4)
print("Addition result: ", result)

# Default parameters
def greet2(name="Guest"):
    print("Hello ", name)

greet2("Alice")
greet2()

# keyword arguments

def greet3(first_name, last_name):
    print("Hello ", first_name, last_name)

greet3(first_name="Alice", last_name="Smith")
greet3(last_name="Johnson", first_name="Bob")

# Global variables

global_var = "I am a global variable"

def print_global_var():
    print(global_var)

print_global_var()

# Modifying global variable inside a function
def modify_global_var():
    global global_var
    global_var = "I am modified global variable"

modify_global_var()
print_global_var()

# function calling another function 
def greet4(name):
    greet1(name)

greet4("Charlie")

import os
# Install in the active environment first: python -m pip install openai
from openai import OpenAI  # type: ignore[import-not-found]

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Explain Python functions in simple terms"}
    ]
)

print(response.choices[0].message.content)