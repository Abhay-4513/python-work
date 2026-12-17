# Create a class Pets from a class Animal and further create a Dog from Pets. Add a method bark to Dog.
class Animal:
    pass

class pets(Animal):
    pass

class dog(pets):
    @staticmethod
    def bark():
        print("Bow Bow")

d = dog()
d.bark()
