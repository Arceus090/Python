list_1 = [2, 4, "Python", 6, 8]
for number in list_1:
    try:
        print(number + 2)
    except:
        print(f"Error occurred while adding to {number}")

# finally = error aae pani garne naae ni garne
list_1 = [2, 4, "Python", 6, 8]
for number in list_1:
    try:
        added_number = number + 2
    except:
        print(f"Error occurred while adding to {number}")
    else:
        print(added_number)
    finally:
        print(f"{number} evaluated sucessfully")

# assert

age = input("enter age")
try:
    age = int(age)
    assert age > 0, "age cannot be zero"
except Exception as e:
    print(e)
    print("Incorrect input. Please try again with correct input")

file_name = input("Enter png Image file:")
try:
    assert file_name.endswith(".png"), "Image file must be png"
    print(f"file {file_name} received successfully")
except Exception as e:
    print(e)

# raising error
