# Write a class Train which has methods to book a ticket, get status and get fare infromation of train running under Indian Railways.

from random import randint

class Train:

    def __init__(self,trainNo):
       self.trainNo = trainNo
       
    def book(self,fro,to):
       print(f"The ticket is booked in train number {self.trainNo} from {fro} to {to}")
     
    def getFare(self,fro,to):
        print(f"The ticket fair from {fro} to {to} is {randint(1111,5555)}")

    def getStatus(self):
      print(f"The train number {self.trainNo} is running on time")

t = Train(224580)
t.book("Pune","Delhi")
t.getFare("Pune","Delhi")
t.getStatus()
