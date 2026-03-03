#Data abstraction in Python is a programming concept that hides complex implementation details
# while exposing only essent
# ial information and functionalities to users.
# In Python, we can achieve data abstraction by using
# abstract classes and abstract classes can be created using abc (abstract base class) module and
# abstractmethod of abc module.

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """
    Abstract Base Class for vehicles, defining a common interface.
    """
    @abstractmethod
    def drive(self):
        """
        Abstract method to be implemented by concrete vehicle types.
        """
        pass

class Car(Vehicle):
    """
    Concrete class representing a Car.
    """
    def drive(self):
        return "Car is driving on the road."

class Boat(Vehicle):
    """
    Concrete class representing a Boat.
    """
    def drive(self):
        return "Boat is sailing on the water."

# Instantiate concrete classes
my_car = Car()
my_boat = Boat()
''''''
# Interact with the objects through the abstracted 'drive' method
print(my_car.drive())
print(my_boat.drive())




'''




from abc import ABC, abstractmethod

# Define an abstract class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass  # This is an abstract method, no implementation here.


# Concrete subclass of Animal
class Dog(Animal):

    def sound(self):
        return "Bark"  # Providing the implementation of the abstract method

# Create an instance of Dog
dog = Dog()
print(dog.sound())  # Output: Bark



from abc import ABC, abstractmethod

class Animal(ABC):
    @property
    @abstractmethod
    def species(self):
        pass  # Abstract property, must be implemented by subclasses

class Dog(Animal):
    @property
    def species(self):
        return "Canine"

# Instantiate the concrete subclass
dog = Dog()
print(dog.species)



'''