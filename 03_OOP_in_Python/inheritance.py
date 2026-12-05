class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."


class Dog(Animal):  # Dog inherits from Animal
    def speak(self):  # Overriding the parent method
        return f"{self.name} barks."


class Cat(Animal):  # Cat inherits from Animal
    def purr(self):  # Adding a new method
        return f"{self.name} purrs."


dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.speak())  # Buddy barks.
print(cat.speak())  # Whiskers makes a sound. (inherited from Animal)
print(cat.purr())   # Whiskers purrs.
print(dog.name)    # Buddy