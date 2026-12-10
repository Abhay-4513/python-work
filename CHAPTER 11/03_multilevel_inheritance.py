class Manager:
  a = 1

class Employee(Manager):
  b = 5

class Programmer(Employee):
  c = 10

o = Manager()
print(o.a)

o = Employee()
print(o.a,o.b)

o = Programmer()
print(o.a,o.b,o.c)
