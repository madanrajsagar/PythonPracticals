# Practical 14 - Method Overriding

print("*****Madanraj Sagar******")
class Animal:
    def sound(self):
        print("Animal makes a sound.")

class Dog(Animal):
    def sound(self):  # Overriding the parent method
        print("Dog barks.")

# Testing Overriding
a = Animal()
d = Dog()

a.sound()  # Output: Animal makes a sound.
d.sound()  # Output: Dog barks.
