# Practical 12 - Part 1: Built-in Modules

import keyword
import math
import numbers
import operator
print (" ******** Madanraj SAGAR *******")
print("Built-in Modules Demo:\n")

# keyword module
print("Python Keywords:", keyword.kwlist)

# math module
print("Square root of 49:", math.sqrt(49))
print("Cosine of 0:", math.cos(0))

# numbers module
x = 10
print("Is x a number?", isinstance(x, numbers.Number))

# operator module
a = 5
b = 3
print("Addition using operator module:", operator.add(a, b))
print("Is a > b?", operator.gt(a, b))
