import json
import os

import numbers

DATA_FILE = "students.json"


def load_data():
    """Loads student data from the JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []  
    return []


def save_data(students):
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


def calculate_total(maths, science, english):
    return maths + science + english


def calculate_percentage(total):
    return total / 3


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def get_result(percentage):
    return "Pass" if percentage >= 50 else "Fail"


def show_menu():
    print("\n--- Student Report Card Manager ---")
    print("1. Add student")
    print("2. View all reports")
    print("3. Search student")
    print("4. Show topper")
    print("5. Show class average")
    print ("6. sort students by name")
    print("7. Exit")
    print("------------------------")

students = load_data()

while True:
    show_menu()
    choice = input("Enter choice: ").strip()

    if choice == "1":
        name = input("Enter a name to add: ").strip().title()
        if name == "":
            print("Name cannot be empty. Please try again.")
            continue

        student_exists = any(s["name"] == name for s in students)

        if student_exists:
            print(f"{name} is already in the list.")
        elif name in [s["name"] for s in students]:
            print(f"{name} is already in the list.")
        elif isinstance(name, numbers.Number):
            print("Name cannot be a number. Please try again.")
        else:
            try:
                maths = float(input("Enter maths marks: "))
                science = float(input("Enter science marks: "))
                english = float(input("Enter english marks: "))
            except ValueError:
                print("Invalid input! Marks must be numbers.")
                continue

            total = calculate_total(maths, science, english)
            percentage = calculate_percentage(total)
            grade = get_grade(percentage)
            result = get_result(percentage)

            student_dict = {
                "name": name,
                "maths": maths,
                "science": science,
                "english": english,
                "total": total,
                "percentage": round(percentage, 2),
                "grade": grade,
                "result": result,
            }

            students.append(student_dict)
            save_data(students)  
            print(f"Marks added and saved for {name}!")

    elif choice == "2":
        if not students:
            print("The list is empty.")
        else:
            print("\n------------------------")
            print("All Student Reports:")
            for idx, s in enumerate(students, start=1):
                print(
                    f"{idx}. {s['name']} | Total: {s['total']} | %: {s['percentage']}% | Grade: {s['grade']} ({s['result']})"
                )
            print("------------------------")

    elif choice == "3":
        if not students:
            print("The list is empty.")
            continue
        name = input("Enter a name to search for: ").strip().title()

        found_student = next((s for s in students if s["name"] == name), None)

        if found_student:
            print(f"\nMatch found for {name}:")
            print(f"Maths: {found_student['maths']}")
            print(f"Science: {found_student['science']}")
            print(f"English: {found_student['english']}")
            print(f"Total: {found_student['total']}")
            print(f"Grade: {found_student['grade']} ({found_student['result']})")
        else:
            print(f"{name} is not in the list.")

    elif choice == "4":
        if not students:
            print("No student data available to determine a topper.")
        else:
            max_student = max(students, key=lambda x: x["total"])
            print(
                f"The topper is {max_student['name']} with {max_student['total']} marks!"
            )

    elif choice == "5":
        if not students:
            print("No students enrolled to calculate class average.")
        else:
            total_class_marks = sum(s["total"] for s in students)
            class_average = total_class_marks / len(students)
            print(f"The class average total score is: {class_average:.2f}")
            
    elif choice == "6":
        if not students:
            print("No students to sort.")
        else:
            students.sort(key=lambda x: x["name"])
            print("Students sorted by name.")
            print("\n------------------------")
            print("All Student Reports:")
            for idx, s in enumerate(students, start=1):
                print(
                    f"{idx}. {s['name']} | Total: {s['total']} | %: {s['percentage']}% | Grade: {s['grade']} ({s['result']})"
                )
            print("------------------------")

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please pick an option between 1 and 6.")