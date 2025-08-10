# Practical 11 - User-defined functions

# a) Function with minimum two arguments
def add_numbers(a, b):
    result = a + b
    return result  # b) Function returning values

# Calling the function
num1 = 10
num2 = 25
sum_result = add_numbers(num1, num2)

# Displaying result
print(f"Sum of {num1} and {num2} is: {sum_result}")
