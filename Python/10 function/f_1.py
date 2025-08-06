def area(l, b):
    area = l * b
    perimeter = 2 * (l + b)
    return area, perimeter


while True:
    length = input("Enter length: ")
    breadth = input("Enter breadth: ")
    if not length.isdigit():
        print("Invalid length. enter a number")
    elif not breadth.isdigit():
        print("Invalid breadth. enter a number")
    else:
        length = float(length)
        breadth = float(breadth)
        break
area_of_rectangle, perimeter_of_rectangle = area(length, breadth)
print(f"Area of rectangle = {area_of_rectangle}")
print(f"Perimeter of rectangle = {perimeter_of_rectangle}")
