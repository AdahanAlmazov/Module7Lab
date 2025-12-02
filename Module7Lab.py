# Adahan
# 11/21/2027

import turtle
import math

# Problem 1: Write a function areaOfCircle(r) which returns the area of a circle of radius r.
# Uses the math module

def areaOfCircle(r):
    """Calculate the area of a circle with radius r."""
    area = math.pi * r ** 2
    return area

radius = 5
print(f"The area of a circle with radius {radius} is {areaOfCircle(radius):.2f}")

#Problem2:
def checkRange(num):
    """Check if num is in the range 1 to 9 (inclusive start, exclusive end)."""
    if num in range(1, 10):
        print(f"{num} is in the range 1-9")
    else:
        print(f"{num} is NOT in the range 1-9")


checkRange(5)
checkRange(12)


#Problem3:
def multiplyList(numbers):
    """Multiply all numbers in a list and return the product."""
    product = 1
    for num in numbers:
        product *= num
    return product

my_list = [5, 2, 7, -1]
print(f"The product of the list {my_list} is {multiplyList(my_list)}")

#Problem4:


def uniqueList(numbers):
    """Return a list of unique elements from the input list."""
    unique = []
    for num in numbers:
        if num not in unique:
            unique.append(num)
    return unique

my_list = [1, 3, 3, 3, 6, 2, 3, 5]
print(f"The unique elements of the list {my_list} are {uniqueList(my_list)}")


#Problem5:

def drawSquare(t, sz):
    """Get turtle t to draw a square of side length sz."""
    for i in range(4):
        t.forward(sz)
        t.left(90)

wn = turtle.Screen()

alex = turtle.Turtle()
alex.color("blue")
size = 150

for i in range(5):
    drawSquare(alex, size)
    alex.penup()
    alex.forward(10)
    alex.left(90)
    alex.forward(10)
    alex.right(90)
    alex.pendown()

    size -= 20   

wn.exitonclick()

#Problem6:

class Car:
    def __init__(self, model, year, color, car_type, manufacturer):
        # Attributes
        self.model = model
        self.year = year
        self.color = color
        self.type = car_type
        self.manufacturer = manufacturer

    # Methods to get attributes
    def get_model(self):
        return self.model
    
    def get_year(self):
        return self.year
    
    def get_color(self):
        return self.color

    def get_type(self):
        return self.type
    
    def get_manufacturer(self):
        return self.manufacturer

    # Method to get full specs
    def fullspecs(self):
        return f"{self.model} {self.year} {self.color} {self.type} {self.manufacturer}"

# Creating car objects
car1 = Car("Sports", 2012, "Blue", "Coupe", "Toyota")
car2 = Car("Sedan", 2020, "Black", "Saloon", "Honda")

# Example usage
print(car1.get_color())         # Blue
print(car1.get_model())         # Sports
print(car2.get_color())         # Black
print(car1.fullspecs())         # Sports 2012 Blue Coupe Toyota
print(car2.fullspecs())         # Sedan 2020 Black Saloon Honda

        