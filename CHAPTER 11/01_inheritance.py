class seniorDeveloper:
    company = "NVIDIA"
    def details(self):
        return (f"The Developer {self.name} is from {self.company}")


class juniorDeveloper(seniorDeveloper):
    company = "LENS"
    def show(self):
        print(f"The junior developer is good at {self.language}")


a = seniorDeveloper()
b = juniorDeveloper()

a.name = "Abhay"
b.name = "Tony"
b.language = "JAVA"

print(a.details())   # here why print is used because the output statement is return inside 'return'
print(b.details())

b.show()   # and here the function will automatically print the statement thus we just need to call the function without printing it like "print(b.details())"
