from students.registration import register_student
from students.marks import calculate_marks

register_student("Piyush")

marks = [80,90,85]

print(f"Total marks: {calculate_marks(marks)}")