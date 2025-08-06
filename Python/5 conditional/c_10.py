u_name = input("Enter your name: ")
hour = int(input("\nEnter the hour (0-23): "))
if 5 <= hour <= 11:
    greeting = "Good Morning"
elif 12 <= hour <= 17:
    greeting = "Good Afternoon"
elif 18 <= hour <= 20:
    greeting = "Good Evening"

elif (0 <= hour <= 4) or (20 <= hour <= 23):
    greeting = "Good Night"
else:
    print("Invalid Time!!!!")

print(f"{greeting}, {u_name}!")