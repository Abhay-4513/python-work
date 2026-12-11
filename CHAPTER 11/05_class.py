class Employee:
    a = 355

    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

j = Employee()
j.a = 328

j.show()
