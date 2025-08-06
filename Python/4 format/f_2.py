# 2
print("\nEnter three fruits and their prices:")


fruit1_name = input("Enter fruit name 1: ")
fruit1_price = float(input("Enter price 1: "))

fruit2_name = input("Enter fruit name 2: ")
fruit2_price = float(input("Enter price 2: "))

fruit3_name = input("Enter fruit name 3: ")
fruit3_price = float(input("Enter price 3: "))

print("\nItem          Price")
print("---------------------")
print(f"{fruit1_name:<12} Rs. {fruit1_price:.2f}")
print(f"{fruit2_name:<12} Rs. {fruit2_price:.2f}")
print(f"{fruit3_name:<12} Rs. {fruit3_price:.2f}")