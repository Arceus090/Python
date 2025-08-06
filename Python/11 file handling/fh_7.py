import csv
import json

with open("C:\\Users\\Predator\\Desktop\\Data Class\\info.json") as file:
    data = json.load(file)

with open(
    "C:\\Users\\Predator\\Desktop\\Data Class\\info.csv", "w", newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=["phone", "name", "course", "year"])
    writer.writeheader()

    for phone, info in data.items():
        writer.writerow(
            {
                "phone": phone,
                "name": info["name"],
                "course": info["course"],
                "year": info["year"],
            }
        )
