# READ


# file_path = "text_file.doc"

# file_obj = open(file_path, "r")
# file_content = file_obj.read()
# file_obj.close()

# print(file_content)

# WRITE

# file_path = "data_science.doc"
# data_content = """
# to wassup i am learning data science
# join the class at 9'o clock
# """
# file_ob = open(file_path, "w")
# file_ob.write(data_content)
# file_ob.close()

# APPEND

# file_path = "data_science.doc"
# data_content = """
# changing the content
# """
# file_ob = open(file_path, "a")
# file_ob.write(data_content)
# file_ob.close()

# READLINES (on by on)
# file_path = "data_science.doc"
# data_content = """
# changing the content
# """
# file_ob = open(file_path, "r")
# for line in file_ob.readlines():
#     print(line)

# file_ob.close()

# file handling default is read always


# context manager (no need to close the file)

# with open(file_path) as file_obj:
#     file_content = file_obj.read()

# print(file_content)


# csv read
# csv csv.reader() library (import csv) csv.DistReader(file)

# csv write

import csv

# file_path_csv = "python_std.csv"
# file_data = [
#     ["Name", "Phone"],
#     ["Abhishu", "98564554"],
#     ["Palsang", "5464664"],
#     ["asutosh", "8973459873"],
# ]

# with open(file_path_csv, "w", newline="") as file:
#     csv_writer = csv.writer(file)
#     csv_writer.writerows(file_data)

# dictionary writer
file_path_csv = "python_dict.csv"
file_data = [
    {"Name": "Abhishu", "Phone": "98564554"},
    {"Name": "Palsang", "Phone": "5464664"},
]

with open(file_path_csv, "w", newline="") as file:
    headers = ["Name", "Phone"]
    csv_writer = csv.DictWriter(file, fieldnames=headers)
    csv_writer.writeheader()
    csv_writer.writerows(file_data)


# json


import json

data = {"name": "Abhishu", "age": "21", "skills": ["python", "sql"]}

json_string = json.dumps(data)  # dumps is to convert json to str
print(json_string)


with open("test.json", "w") as file:
    json.dump(
        data, file, indent=4
    )  # dump = write   # indent = proper json documentation

# json read
with open("test.json") as file:
    content = json.load(file)  # load = read

print(content)
