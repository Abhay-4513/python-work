class seniorDeveloper:
    name = "prime"
    company = "Optimus"
    def details(self):
        return (f"The Developer {self.name} is from {self.company}")


class juniorDeveloper:
    language = "Java"
    def show(self):
        print(f"The developer is good at {self.language}")

class intern(seniorDeveloper,juniorDeveloper):
    pass

c = intern()
print(c.details())
c.show()
