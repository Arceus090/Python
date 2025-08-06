with open("C:\\Users\\Predator\\Desktop\\Data Class\\python.txt") as file:
    content = file.read()

replaced_string = content.replace("Python", "Java")

with open("C:\\Users\\Predator\\Desktop\\Data Class\\java.txt", "w") as file:
    file.write(replaced_string)
