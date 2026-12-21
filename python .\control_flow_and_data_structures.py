print("=" * 40)
print("   STUDENT GRADE CALCULATOR")
print("=" * 40)

# Function to calculate grade and comment
def calculate_grade(average):

    if average >= 90:
        return "A", "Excellent!"

    elif average >= 80:
        return "B", "Very Good!"

    elif average >= 70:
        return "C", "Good!"

    elif average >= 60:
        return "D", "Needs Improvement"

    else:
        return "F", "Failed - Please seek help"


# Function to get valid marks
def get_marks(subject):

    while True:
        try:
            marks = float(input(subject + ": "))

            if 0 <= marks <= 100:
                return marks

            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Enter numbers only.")


# Main program
print("=" * 43)
print("       STUDENT GRADE CALCULATOR")
print("=" * 43)

students = []

number_of_students = int(input("\nNumber of students: "))


# Get student details
for i in range(number_of_students):

    print("\n=== STUDENT", i + 1, "===")

    name = input("Name: ")

    math = get_marks("Math")
    science = get_marks("Science")
    english = get_marks("English")

    # Calculate average
    average = (math + science + english) / 3

    # Get grade and comment
    grade, comment = calculate_grade(average)

    # Store student information
    student = {
        "name": name,
        "average": average,
        "grade": grade,
        "comment": comment
    }

    students.append(student)


# ==========================================
#             RESULTS SUMMARY
# ==========================================

print("\n" + "=" * 43)
print("             RESULTS SUMMARY")
print("=" * 43)

print("Name           | Avg  | Grade | Comment")
print("---------------+------+-------+-----------------")

for student in students:

    print(f"{student['name']:<15}| "
          f"{student['average']:<5.1f}| "
          f"{student['grade']:^7}| "
          f"{student['comment']}")


# ==========================================
#             CLASS STATISTICS
# ==========================================

# Calculate class average
total_average = 0

for student in students:
    total_average += student["average"]

class_average = total_average / len(students)

# Find highest and lowest averages
highest = max(students, key=lambda s: s["average"])
lowest = min(students, key=lambda s: s["average"])

print("\n" + "=" * 43)
print("           CLASS STATISTICS")
print("=" * 43)

print("Total Students:", len(students))
print(f"Class Average: {class_average:.1f}")

print(f"Highest Average: {highest['average']:.1f} "
      f"({highest['name']})")

print(f"Lowest Average: {lowest['average']:.1f} "
      f"({lowest['name']})")

print("=" * 43)

