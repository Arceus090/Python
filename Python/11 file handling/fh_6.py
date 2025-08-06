import json

data = {
    "9843": {"name": "Abhishu", "course": "Data Science", "year": 2025},
    "9844": {"name": "John", "course": "Python", "year": 2024},
    "9845": {"name": "Alex", "course": "Java", "year": 2026},
    "9846": {"name": "Bruno", "course": "React", "year": 2025},
}

with open("C:\\Users\\Predator\\Desktop\\Data Class\\info.json", "w") as file:
    json.dump(data, file, indent=4)
