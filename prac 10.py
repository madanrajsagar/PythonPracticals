# Practical 10 - Part 1: Math Built-in Functions

import math

print("Math Built-in Functions Demo:\n")

# Square root
num = 16
print(f"Square root of {num} is:", math.sqrt(num))

# Power
base = 2
exponent = 5
print(f"{base} to the power of {exponent} is:", math.pow(base, exponent))

# Ceiling and floor
decimal_num = 7.6
print("Ceiling of", decimal_num, "is:", math.ceil(decimal_num))
print("Floor of", decimal_num, "is:", math.floor(decimal_num))

# Pi value
print("Value of pi is:", math.pi)

# Factorial
n = 5
print(f"Factorial of {n} is:", math.factorial(n))


# Practical 10 - Part 2: String Built-in Functions

print("\nString Built-in Functions Demo:\n")

text = "  Hello, Python World!  "

# Length of string
print("Length of string:", len(text))

# Convert to uppercase and lowercase
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())

# Strip whitespace
print("Stripped text:", text.strip())

# Replace part of string
print("Replace 'Python' with 'Java':", text.replace("Python", "Java"))

# Split string into list
print("Split by comma:", text.split(','))

# Check if string starts/ends with a substring
print("Starts with '  Hello':", text.startswith("  Hello"))
print("Ends with 'World!  ':", text.endswith("World!  "))

# Count occurrences
print("Count of 'o':", text.count('o'))

