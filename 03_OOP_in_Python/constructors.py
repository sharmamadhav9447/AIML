class Student:
    # Yeh Constructor hai
    def __init__(self, name, age):
        self.name = name  # Object ka naam set kar rahe hain
        self.age = age    # Object ki umar set kar rahe hain

    def show_details(self):
        print(f"Naam: {self.name}, Umar: {self.age}")

# Object banate hi __init__ apne aap chalega
s1 = Student("Rahul", 20)
s2 = Student("Priya", 22)

# Details print karna
s1.show_details()
s2.show_details()