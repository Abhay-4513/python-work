class Employee:
    a = 355

    @classmethod
    def show(me):
        print(f"The class attribute of a is {me.a}")

    @property
    def name(self):
      return self.jname

    @name.setter
    def name(self,value):
      self.jname = value

j = Employee()
j.a = 328
j.name = "toki"
print(j.name)

j.show()
