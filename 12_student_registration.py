
def register_student(name, roll, course="MCA", *marks, **details):

    print("\n----- STUDENT DETAILS -----")

    print("Name:", name)
    print("Roll Number:", roll)
    print("Course:", course)

    print("\n----- SUBJECT MARKS -----")

    for i, mark in enumerate(marks, start=1):
        print(f"Subject {i}: {mark}")

    print("\n----- ADDITIONAL DETAILS -----")

    for key, value in details.items():
        print(f"{key}: {value}")


register_student(
    "Priyanshu",
    101,
    "MCA",
    85,
    90,
    95,
    semester=1,
    city="Roorkee",
    college="RIT"
)
