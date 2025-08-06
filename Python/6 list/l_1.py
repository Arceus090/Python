#1
student_marks = [45, 40, 60, 72, 55]  


marks = min(student_marks)
if marks < 40 :
    print("You've failed!")
else:
    total_marks = sum(student_marks)
    percentage = (total_marks / 500) * 100
    print(f"Congratulations! You've passed with {percentage:.2f}%")



 