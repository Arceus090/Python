# 6
input_string = input("\nEnter a string: ")
if input_string == input_string[::-1]:
    print(f"{input_string} is a palindrome.")
else:
    print(f"{input_string} is not a palindrome.")