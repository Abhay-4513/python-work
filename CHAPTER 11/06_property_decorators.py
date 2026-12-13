class Employee:
    a = 355

    @classmethod
    def show(me):
        print(f"The class attribute of a is {me.a}")

    @property
    def name(self):
      return f"{self.jname} {self.aname}"

    @name.setter
    def name(self,value):
      self.jname = value.split(" ")[0]
      self.aname = value.split(" ")[1]

j = Employee()
j.a = 328
j.name = "tony stark"
print(j.jname,j.aname)

j.show()
