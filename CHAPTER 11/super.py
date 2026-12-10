class Manager:
  def __init__(self):
    print("This is the constructor of Manager class")
  a = 1

class Employee(Manager):
  def __init__(self):
    super().__init__()
    print("This is the constructor of Employee class")
  b = 5

class Programmer(Employee):
  def __init__(self):
    super().__init__()
    print("This is the constructor of Programmer class")
  c = 10

# o = Manager()
# print(o.a)

# o = Employee()
# print(o.a,o.b)

o = Programmer()
print(o.a,o.b,o.c)
