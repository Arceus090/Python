from datetime import datetime


def calculate_age(dob_str):
    try:
        dob = datetime.strptime(dob_str, "%Y-%m-%d")  # expects YYYY-MM-DD format
    except ValueError:
        raise Exception("Invalid DOB format. Use YYYY-MM-DD.")

    today = datetime.today()

    if dob > today:
        raise Exception("DOB cannot be in the future.")
    # age = year_difference - (1 if birthday not reached else 0)
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age


dob_input = input("Enter your DOB (YYYY-MM-DD): ")
try:
    age = calculate_age(dob_input)
    print(f"Your age is: {age}")
except Exception as e:
    print("Error:", e)
