
#In Python, encapsulation refers to the bundling of data (attributes) and methods (functions)
# that operate on the data into a single unit, typically a class.
# It also restricts direct access to some components, which helps protect the integrity of the data and
# ensures proper usage.


#Encapsulation is the process of hiding the internal state of an object and
# requiring all interactions to be performed through an object's methods. This approach:

#Provides better control over data.
#Prevents accidental modification of data.
#Promotes modular programming.
#Python achieves encapsulation through public, protected and private attributes.


class Public:
    def __init__(self):
        self.name = "John"  # Public attribute

    def display_name(self):
        print(self.name)  # Public method

obj = Public()
obj.display_name()  # Accessible
print(obj.name)  # Accessible

'''
#Protected members are identified with a single underscore (_).
#They are meant to be accessed only within the class or its subclasses.
'''
class Protected:
    def __init__(self):
        self._age = 30  # Protected attribute


class Subclass(Protected):
    def display_age(self):
        print(self._age)  # Accessible in subclass

obj = Subclass()
obj.display_age()

'''



#Private members are identified with a double underscore (__)
# and cannot be accessed directly from outside the class.
# Python uses name mangling to make private members inaccessible by renaming them internally.

class Private:
    def __init__(self):
        self.__salary = 50000  # Private attribute

    def salary(self):
        return self.__salary  # Access through public method


obj = Private()
print(obj.salary())  # Works
print(obj.__salary)  # Raises AttributeError


