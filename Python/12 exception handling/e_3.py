import csv
import json
from e_2 import calculate_age
from e_1 import can_drink

csv_file_path = "C:\\Users\\Predator\\Desktop\\Data Class\\info_drink.csv"
json_output_path = "C:\\Users\\Predator\\Desktop\\Data Class\\drinks_count.json"

soft_drink = 0
hard_drink = 0

try:
    with open(csv_file_path, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            dob = row["DOB"].strip()
            print(f"Raw DOB: '{dob}'")

            try:
                age = calculate_age(dob)
                if can_drink(age):
                    hard_drink += 1
                else:
                    soft_drink += 1
            except Exception as e:
                print(f"Skipping record due to error: {e}")
except Exception as e:
    print("Error reading CSV file:", e)


result = {"hard_drink": hard_drink, "soft_drink": soft_drink}

try:
    with open(json_output_path, "w") as json_file:
        json.dump(result, json_file, indent=4)
    print("Drink count saved to drinks_count.json")
except Exception as e:
    print("Error writing to JSON file:", e)
