# Can you change the self parameter inside a class to something else. Try changing self to "slf" for "anyName" and see the effects.

from random import randint 
class Train:

    def __init__(slf,trainNo):
       slf.trainNo = trainNo
       
    def book(slf,fro,to):
       print(f"The ticket is booked in train number {slf.trainNo} from {fro} to {to}")
     
    def getFare(self,fro,to):
        print(f"The ticket fair from {fro} to {to} is {randint(1111,5555)}")

    def getStatus(slf):
      print(f"The train number {slf.trainNo} is running on time")

t = Train(224580)
t.book("Pune","Delhi")
t.getFare("Pune","Delhi")
t.getStatus()
