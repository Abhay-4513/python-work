class Employee:
    language = "Java"  # class attribute
    salary  = 2500000

abhay = Employee()
abhay.name = "Abhay"   # object(instance) attribute 
print(abhay.name,abhay.language,abhay.salary)

janvi = Employee()
janvi.name = "Janvi"
print(janvi.name,janvi.language,janvi.salary)


# here "name" is object (instance) attribute while "language" and "salary" are class attributes because they directly belong to the class.