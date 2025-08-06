# 3
name = input("\nEnter your name: ")
marks_obtained = float(input("Enter marks obtained: "))
total_marks = float(input("Enter total marks: "))
percentage = (marks_obtained / total_marks) * 100
print(f"{name}, you have scored {percentage:.2f}% in the exam.")