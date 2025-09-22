def calculate_square(num):
    print (num **2)

num = int(input("Enter a number: "))
calculate_square(num)

#-- Polymorphism in Python --

def multiply(a, b):
    return a * b
print(multiply(2, 3))        # Integer multiplication
#print(multiply('a', 4.0))    # Float multiplication not allowed with string
print(multiply('abc', 3))  # String multiplication

# area and circumference of circle
import math

def circle_properties(radius):
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference  # return two values 

r = float(input("Enter the radius of the circle: "))
area, circumference = circle_properties(r) # handle two return values from Function
print(f"Area: {area.__ceil__()}")
print(f"Circumference: {circumference}")


