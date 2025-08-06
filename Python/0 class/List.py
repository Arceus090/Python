student_list = ["Ishan", 22, "Shyam", 25, "Ram", 26]
print(student_list)

third_item = student_list[2]
print(third_item)


two_d_list = [["Ishan", 22], ["ram", 23], ["alishan", 25]]
print(two_d_list[1], [1])

student_list2 = ["Ishan", 22, "Shyam", 25, "Ram", 26]
sliced_data = student_list2[1:4]
print(sliced_data)

courses = ["Python", "Data Science"]
front_end = ["React", "angular"]
merged_course = courses + front_end
print(len(merged_course))

courses = ["Python", "Data Science", "React", "angular"]
joined_courses = ", ".join(courses)
print(joined_courses)

courses = ["Python", "Data Science", "React", "angular"]
duration = [1, 2, 1, 1, 5]

ds_index = courses.index("angular")
ds_duration = duration[ds_index]
print(ds_duration)

python_count = courses.count("Python")
print(python_count)
# reverse() =[::-1]
