age = int(input("Enter age: "))


def can_drink(age):
    if type(age) != int:
        raise TypeError("Age must be an integer.")
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age > 100:
        raise AssertionError("Age cannot be greater than 100.")
    return age >= 18


if can_drink(age):
    print("You are allowed to drink.")
else:
    print("You are not allowed to drink.")
