customer_name = input("\nEnter your name: ")
license_age = int(input("Enter your age for driving license: "))

if 18 <= license_age <= 70:
    print(f"{customer_name}, you are eligible for driving.")
else:
    print(f"{customer_name}, you are not eligible for driving.")