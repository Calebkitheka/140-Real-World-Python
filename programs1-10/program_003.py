# write a program to calculate the material needed for a construction project #
length = float(input("Enter the length of the area in meters: 10.0 "))
width = float(input("Enter the width of the area in meters: 5.0 "))
area = length * width  
material_needed = area * 2.5  # Assuming 2.5 units of material needed per square meter
print(f"Total Area: {area:.2f} square meters")
print(f"Material Needed: {material_needed:.2f} units")
# This program calculates the area of a rectangular space and the amount of material needed based on a given rate. The user inputs the length and width, and the program outputs the total area and the material required.
# The program uses basic arithmetic operations to perform the calculations and formats the output to two decimal places for better readability.
# The program can be further enhanced by allowing the user to input the material rate, making it more flexible for different projects. Additionally, error handling can be added to ensure that the inputs are valid numbers.

# write a program to calculate the area of a circle and the circumference #
radius = float(input("Enter the radius of the circle in meters: 5.0 "))
import math
area_circle = math.pi * radius ** 2
circumference = 2 * math.pi * radius
print(f"Area of the Circle: {area_circle:.2f} square meters")
print(f"Circumference of the Circle: {circumference:.2f} meters")
# This program calculates the area and circumference of a circle based on the radius provided by the user
# It uses the math module to access the value of pi and performs the necessary calculations using the formulas for area and circumference of a circle
# The results are formatted to two decimal places for better readability. The program can be further enhanced
# by adding error handling to ensure that the input is a valid number and by allowing the user to choose between calculating area, circumference, or both.

# write a program to calculate the material needed for a construction triangular solar panel roof section
base = float(input("Enter the base length of the triangle in meters: 10.0 "))
height = float(input("Enter the height of the triangle in meters: 5.0 "))
area_triangle = 0.5 * base * height
material_needed = area_triangle * 2.5  # Assuming 2.5 units of material needed per square meter
print(f"Area of the Triangle: {area_triangle:.2f} square meters")
print(f"Material Needed: {material_needed:.2f} units")