# SIMPLE MATH MODULE

# Basic math operation

def add(a, b):
    # Add two numbers together    
    
    return a + b

def subtract(a, b):
    # Subtract b from a

    return a - b

def multiply(a ,b):
    # Multipy two numbers

    return a * b

def divide( a, b):
    # Divide a by b

    if b == 0:
        return "Error : Cannot divide by 0"
    return a / b

def square_root(number):
    # Finds the square root of a number

    if number < 0:
        return "Error: Cannot find the square root of a negative number!"
    return number ** 0.5

def average(numbers):
    # Calculate the average of a list of nummbers\

    if not numbers:
        return "Error: List is empty"
    return sum(numbers) / len(numbers)
