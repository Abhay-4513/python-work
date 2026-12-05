# Create a class with a class attribute a; create an object from it and set 'a' directly using object. a = 0.

class three:
    a = 5

o = three()
print(o.a)  # This is a class attribute thus class attribute is print and not instance 
o.a = 0  # this is a instance attribute 
print(o.a)  # at this point the value will be changed to 0 but not permanently. (instance attribut is present so it will print it.)
print(three.a) # this will give the original value   (print's class attribute.)
