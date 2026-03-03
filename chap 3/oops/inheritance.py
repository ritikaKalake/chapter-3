'''
Python Inheritance
Inheritance allows us to define a class
that inherits all the methods
and properties from another class.

Parent class is the class being inherited from,
also called base class.



Child class is the class that inherits from another
class, also called derived class.
* Types of inheritance
Single Inheritance
Multiple Inheritance
Multilevel Inheritance
Hierarchical Inheritance
Hybrid Inheritance
#simple inheritance
In python, a derived class can inherit base class by just
mentioning the base
in the bracket after the derived class name.

class Animal:
    def speak(self):
        print("Animal Speaking")
#child class Dog inherits the base class Animal
class Dog(Animal):

    def bark(self):
        print("dog barking")

d = Dog()
d.bark()
d.speak()


class Rectangle:
    def rec_area(self,height,width):

        area=height*width
        print("Area of Rectange:",area)

class Square(Rectangle):
    def squ_area(self,side):
        area=side*side
        print("area of Square",area)

obj=Square()
obj.rec_area(10,20)
obj.squ_area(12)



#Python Multiple inheritance
Python provides us the flexibility to inherit multiple base
classes in the child class.
#The syntax to perform multiple inheritance is given below.

class Base1:
    <class-suite>

class Base2:
    <class-suite>
.
.
.
class BaseN:
    <class-suite>

class Derived(Base1, Base2, ...... BaseN):
    <class-suite>


class Parent:
    def func1(self):
        print("this is function 1")
class Parent2:
    def func2(self):
        print("this is function 2")
class Child(Parent , Parent2):
    def func3(self):
        print("this is function 3")

ob = Child()
ob.func1()
ob.func2()
ob.func3()




class Calculation1:
    def Summation(self,a,b):

        return a+b;
class Calculation2:
    def Multiplication(self,a,b):
        return a*b;
class Derived(Calculation1,Calculation2):
    def Divide(self,a,b):
        return a/b;
d = Derived()

print("Add is ",d.Summation(12,2))
print(d.Multiplication(10,20))
print(d.Divide(10,20))



class Rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("Area of Rectange:",area)

class Square:
    def squ_area(self,side):
        area=side*side
        print("area of Square",area)

class Tringle(Rectangle,Square):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of Tringle",area)

obj=Tringle()
obj.rec_area(10,20)
obj.squ_area(12)
obj.tri_area(12,25)



# Multi-Level inheritance
Multi-level inheritance is archived when a derived class
inherits another derived class. There is no limit on the
number of levels up to which,
the multi-level inheritance is archived in python.

'''
class Animal:
    def speak(self):
        print("Animal Speaking")

#The child class Dog inherits the base class Animal
class Dog(Animal):
    def bark(self):
        print("dog barking")

#The child class Dogchild inherits another child class Dog

class DogChild(Dog):
    def eat(self):
        print("Eating bread...")
d = DogChild()
d.bark()
d.speak()
d.eat()
'''



class Rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("Area of rectangle:",area)

class Square(Rectangle):
    def squ_area(self,side):
        area=side*side
        print("area of Square",area)

class Tringle(Square):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of Tringle",area)

obj=Tringle()
obj.rec_area(10,20)
obj.squ_area(12)
obj.tri_area(12,25)





#Hierarchical Inheritance
#Hierarchical inheritance involves multiple inheritance
#from the same base or parent class.
class Parent:
      def func1(self):
          print("this is function 1")
class Child(Parent):
      def func2(self):
          print("this is function 2")
class Child2(Parent):
      def func3(self):
          print("this is function 3")

obj=Child()
obj.func1()
obj.func2()
obj2=Child2()
obj2.func3()
obj2.func1()





class Rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("Area of Rectange:",area)

class Square(Rectangle):
    def squ_area(self,side):
        area=side*side
        print("area of Square",area)

class Tringle(Rectangle):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of Tringle",area)

obj=Square()
obj.squ_area(3)
obj.rec_area(2,3)
obj2=Tringle()
obj2.tri_area(3,4)




Hybrid Inheritance
Hybrid inheritance involves
multiple inheritance taking place in a single program


class Rectangle():
    def rec_area(self,height,width):
        area=height*width
        print("Area of Rectange:",area)

class Square():
    def squ_area(self,side):
        area=side*side
        print("area of Square",area)

class Tringle(Rectangle,Square):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of Tringle",area)

class Circle(Tringle):
    def cir_area(self,radius):
        area=3.14*radius*radius
        print("Area of circle:",area)
obj=Circle()
obj.rec_area(10,20)
obj.squ_area(5)
obj.tri_area(12,25)
obj.cir_area(3)
'''