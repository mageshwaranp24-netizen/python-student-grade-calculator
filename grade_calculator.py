print("STUDENT GRADE CALCULATOR")

name = input("Enter student name: ")

mark1 = int(input("Enter mark for Subject 1: "))
mark2 = int(input("Enter mark for Subject 2: "))
mark3 = int(input("Enter mark for Subject 3: "))
mark4 = int(input("Enter mark for Subject 4: "))
mark5 = int(input("Enter mark for Subject 5: "))

total = mark1 + mark2 + mark3 + mark4 + mark5
average = total / 5

print("\n----- RESULT -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
elif average >= 50:
    grade = "E"
else:
    grade = "F"

if all(mark >= 35 for mark in [mark1, mark2, mark3, mark4, mark5]):
    result = "PASS"
else:
    result = "FAIL"

print("Grade:", grade)
print("Result:", result)
