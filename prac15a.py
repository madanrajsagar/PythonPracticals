# Practical 15 - Multiple Inheritance


print("******* Madanraj Sagar ******")
class Father:
    def father_info(self):
        print("Father: Works in IT company")

class Mother:
    def mother_info(self):
        print("Mother: School teacher")

# Child inherits from both Father and Mother
class Child(Father, Mother):
    def child_info(self):
        print("Child: Loves to play football")

# Testing
c1 = Child()
c1.father_info()
c1.mother_info()
c1.child_info()
