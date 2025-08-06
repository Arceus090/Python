
string = input("\nEnter a string  : ")
# 7. Display the fifth and last character of the string
if len(string) < 5:
    print("String is too short.")
else:
    fifth_char = string[4]  
    last_char = string[-1]  
    print("Fifth character:", fifth_char, "Last character:", last_char)