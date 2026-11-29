class Student:
    name = "Abhay"
    Roll_no = 255
    subject = "A.I"

report = Student()
report.subject = "M.L"  # instance attribute, take preference over class attributes during assignmenet and retrieval.

print(report.name,report.Roll_no,report.subject)