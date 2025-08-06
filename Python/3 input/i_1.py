"""
This script performs various input/output operations based on user input.
1. It calculates the Celsius temperature from Fahrenheit.
2. It calculates the amount returned after 3 months of investment.
3. It computes the area and perimeter of a circle based on its diameter.
4. It demonstrates variable swapping.
5. It converts a number into binary, hexadecimal, and octal formats.
6. It performs string operations including title case, reversal, and vowel counting.
"""



# User Input for Basics

# 1. Convert Fahrenheit to Celsius
fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) / 1.8
print("Temperature in Celsius", celsius)