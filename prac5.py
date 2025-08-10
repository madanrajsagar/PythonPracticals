# Practical 5: Demonstrate use of looping statements
print (" ******** Madanraj SAGAR *******")
# 1) While Loop
print("1) While Loop Example:")
i = 1
while i <= 5:
    print("Count:", i)
    i += 1

print("\n--------------------------\n")

# 2) For Loop
print("2) For Loop Example:")
for num in range(1, 6):
    print("Number:", num)

print("\n--------------------------\n")

# 3) Nested Loops
print("3) Nested Loops Example (Multiplication Table 1 to 3):")
for i in range(1, 4):
    for j in range(1, 6):
        print(f"{i} x {j} = {i*j}")
    print()  # Newline for better readability
