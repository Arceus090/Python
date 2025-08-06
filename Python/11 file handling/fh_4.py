import os

python_size = (
    os.path.getsize("C:\\Users\\Predator\\Desktop\\Data Class\\python.txt") / 1024
)  # KB
java_size = (
    os.path.getsize("C:\\Users\\Predator\\Desktop\\Data Class\\java.txt") / 1024
)  # KB

print(f"python.txt size: {python_size:.2f} KB")
print(f"java.txt size: {java_size:.2f} KB")
