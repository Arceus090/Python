# 5. Convert a number to binary, hexadecimal, and octal
num = int(input("Enter a number to convert : "))  
binary = bin(num)  
hexadecimal = hex(num)  
octal = oct(num)  
print("Number: ",num, "Binary:",binary, "Hexadecimal:",hexadecimal, "Octal:", octal)