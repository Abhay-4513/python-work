# Create a class 'Programmer' for storing information of few prgrammers working at microsoft

class Programmer():
    company = "Microsoft"

    def __init__(self,name,position,salary,ID):

        self.name = name
        self.position = position 
        self.salary = salary 
        self.ID = ID


p = Programmer("Abhay","AI-engineer",3550000,355)

print(f"{p.company}\n{p.name}\n{p.position}\n{p.salary}\n{p.ID}")