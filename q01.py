marks = [78, 45, 92, 33, 67, 88]

passed = 0

for mark in marks:
    if mark >= 40:
        print(mark, "Pass")
        passed += 1
    else:
        print(mark, "Fail")

print("Passed:", passed)


cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]
for city in cities:
    if len(city) > 6:
        print(city)