# 6. Check if a string can be converted to numeric data type
s = input("\nEnter a  : ")
try:
    num = float(s)  
    print("The string can be converted to a numeric data type.")
except ValueError:
    print("The string cannot be converted to a numeric data type.")
