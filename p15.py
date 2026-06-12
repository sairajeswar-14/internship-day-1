name = input("Enter student's name: ")
maths = float(input("Enter marks in Maths (out of 100): "))
physics = float(input("Enter marks in Physics (out of 100): "))
chemistry = float(input("Enter marks in Chemistry (out of 100): "))
total_marks = maths + physics + chemistry

if total_marks >= 270:
    grade = "A"
elif total_marks >= 240:
    grade = "B"
elif total_marks >= 210:
    grade = "C"
elif total_marks >= 180:
    grade = "D"
else:
    grade = "F"

print("\n--- Final Student Report ---")
print(f"Student Name : {name}")
print(f"Total Marks  : {total_marks} / 300")
print(f"Final Grade  : {grade}")
