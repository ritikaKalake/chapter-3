#Polymorphism is a foundational concept in programming that allows entities like functions,
# methods or operators to behave differently based on the type of data they are handling.
#Derived from Greek, the term literally means "many forms".
'''
class Car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Boat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  x.move()




def add(a, b):
    return a + b

print(add(3, 4))  # Integer addition
print(add("Hello, ", "World!"))  # String concatenation
print(add([1, 2], [3, 4]))  # List concatenation

'''

class Shape:
  def area(self):
    return "Undefined"


class Rectangle(Shape):
  def __init__(self, length, width):
    self.length = length
    self.width = width

  def area(self):
    return self.length * self.width


class Circle(Shape):
  def __init__(self, radius):
    self.radius = radius

  def area(self):
    return 3.14 * self.radius ** 2


shapes = [Rectangle(2, 3), Circle(5)]
for shape in shapes:
  print(f"Area: {shape.area()}")





class Animal:
    def sound(self):
      return "Some generic sound"


class Dog(Animal):
  def sound(self):
    return "Bark"


class Cat(Animal):
  def sound(self):
    return "Meow"


# Polymorphic behavior
animals = [Dog(), Cat(), Animal()]
for animal in animals:
  print(animal.sound())  # Calls the overridden method based on the object type



'''