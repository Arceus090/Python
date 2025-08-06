# 3. Calculate area and perimeter of a circle
diameter = float(input("Enter the diameter of the circle : "))  
r = diameter / 2  
pi = 3.14  # Value of pi
area = pi * r ** 2  
perimeter = 2 * pi * r  
print("Area of the circle: ",area)
print("Perimeter of the circle",perimeter)