# Add a static method in problem 2, to greet the user with hello.

# Create a class 'Claculator' capable of finding square , cube and square root of a number

class Calculator():

    def square(self,n):
        square = n*n
        print(f"The Square of the give number is : {square}")

    def cube(self1,n):
        cube = n*n*n
        print(f"The cube of the give number is : {cube}")

    def squareroot(self2,n):
        squareroot = n**1/2
        print(f"The Squareroot of the give number is : {squareroot}")

    @staticmethod
    def greet():
      print("Hello user !")
n = int(input("Enter a number : "))

c = Calculator()
a.greet()
c.square(n)
c.cube(n)
c.squareroot(n)
