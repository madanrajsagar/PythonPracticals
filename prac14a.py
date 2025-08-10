# Practical 14 - Method Overloading (Simulated using default arguments)

class OverloadDemo:
    def greet(self, name=None):
        if name:
            print(f"Hello, {name}!")
        else:
            print("Hello!")

# Testing Overloading
obj = OverloadDemo()
obj.greet()         # No argument
obj.greet("Alice")  # One argument
