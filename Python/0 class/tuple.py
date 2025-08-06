# Input a list from the user (comma-separated values)
user_input = input("Enter list elements separated by commas: ")

# Split the input into list
list_values = user_input.split(',')

# Convert list to tuple
tuple_values = tuple(list_values)

print("Tuple:", tuple_values)
