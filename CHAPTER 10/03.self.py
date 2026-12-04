class Employee:
    language = "Java"  # class attribute
    salary  = 2500000

    def getInfo(self):
        print(f"The language is : {self.language} and the salary is : {self.salary}")

abhay = Employee()
abhay.getInfo()    # Employee.getInfo(harry) , we can also write in this way also 
