# Create a dictionary to store student names as keys and their scores in three subjects as
# values (in a list). Write functions to:
# a. Display the average marks of each student
# b. Find the topper
# c. Update the marks of a student

students = {
    "Alice": [85, 90, 78],
    "Bob": [92, 88, 95],
    "Charlie": [70, 75, 80]
}

def display_averages(students_dict):
    print("Average marks of each student:")
    for student, marks in students_dict.items():
        avg = sum(marks) / len(marks)
        print(f"{student}: {avg:.2f}")

def find_topper(students_dict):
    topper = None
    highest_avg = -1
    for student, marks in students_dict.items():
        avg = sum(marks) / len(marks)
        if avg > highest_avg:
            highest_avg = avg
            topper = student
    print(f"Topper: {topper} with average marks {highest_avg:.2f}")

def update_marks(students_dict, student_name, new_marks):
    if student_name in students_dict:
        students_dict[student_name] = new_marks
        print(f"Updated marks for {student_name}: {new_marks}")
    else:
        print(f"{student_name} not found in the records.")

display_averages(students)
find_topper(students)

update_marks(students, "Alice", [88, 92, 85])
display_averages(students)
