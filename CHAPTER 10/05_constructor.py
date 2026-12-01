class Employee():
    language = "Java"
    salary = 3500000

    def __init__(self,name,language,salary):

        self.name = name
        self.language = language
        self.salary = salary
        print("This is a Dunder methode , it will be called automatically !")

abhay = Employee("Abhay","C++",2500000)
# abhay.name = "Abhay"

print(abhay.name,abhay.language,abhay.salary)