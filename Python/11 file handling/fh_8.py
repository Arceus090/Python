import csv
import json

info_copy = {}

with open("C:\\Users\\Predator\\Desktop\\Data Class\\info.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        phone = row["phone"]
        info_copy[phone] = {
            "name": row["name"],
            "course": row["course"],
            "year": int(row["year"]),
        }
        print(row)

with open("C:\\Users\\Predator\\Desktop\\Data Class\\info_copy.json", "w") as file:
    json.dump(info_copy, file, indent=4)
