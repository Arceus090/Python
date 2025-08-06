import csv
import random


with open("users.csv", "r", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    users = list(reader)


winners = random.sample(users, 3)

for winner in winners:
    print(f"Congratulation!! {winner['Name']}. You won.")
