students = [
    {"name": "Ali", "marks": [80, 75, 90]},
    {"name": "Sara", "marks": [95, 88, 92]},
    {"name": "Ahmed", "marks": [55, 62, 48]},
]

topper = ""
highest_avg = 0

for student in students:
    name = student["name"]
    marks = student["marks"]

    average = sum(marks) / len(marks)

    result = "Pass" if average >= 60 else "Fail"

    print(f"{name} {average:.2f} {result}")

    if average > highest_avg:
        highest_avg = average
        topper = name

print("Topper:", topper)