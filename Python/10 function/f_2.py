
user_input_list =input('Enter numbers separated by space: ').split()

total = sum(map(lambda number: float(number), user_input_list))
print (total)



