# Student Grade Manager

Students = []

def Menu():
    while True:
        print("""
========= STUDENT GRADE MANAGER =========

1. Add Student
2. Calculate Average
3. Calculate Grade
4. Find Topper and Lowest
5. Print Report
6. Exit

=========================================
""")

        try:
            menu = int(input("Enter choice: "))
        except ValueError:
            print("Incorrect Choices!")
            continue

        match menu:
            case 1:
                Add_students()
            case 2:
                Cal_Avg()
            case 3:
                Grade_Student()
            case 4:
                Topper_Lower()
            case 5:
                Print_Report()
            case 6:
                print("Visit Again!")
                break
            case _:
                print("Enter 1 to 6")


def Add_students():

    name = input("Enter name: ").strip()

    # Validate name
    if not name.replace(" ", "").isalpha():
        print("Incorrect Name!")
        return

    # Check duplicate names
    for student in Students:
        if name.lower() == student["name"].lower():
            print("Student Already Exists!")
            return

    marks = []

    # Take 3 valid marks
    for i in range(1, 4):

        while True:
            try:
                mark = int(input(f"Enter {i} Marks: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Enter marks between 0 and 100!")

            except ValueError:
                print("Enter Integers!")

    Student = {
        "name": name,
        "marks": marks
    }

    Students.append(Student)

    print("Student Added Successfully!")
    print(f"Student Name: {Students[-1]['name']}")
    print(f"Student Marks: {Students[-1]['marks']}")


def Cal_Avg():

    Avg_name = input("Enter Name for Calculating Average: ").strip()

    for student in Students:

        if Avg_name.lower() == student["name"].lower():

            marks = student["marks"]

            if len(marks) > 0:
                average = sum(marks) / len(marks)
                print("Average:", average)
                return average

            else:
                print("No marks available!")
                return None

    print("Student Not Found!")
    return None


def Grade_Student():

    result = Cal_Avg()

    if result is None:
        return

    if result >= 90:
        print("Grade A")

    elif result >= 75:
        print("Grade B")

    elif result >= 50:
        print("Grade C")

    else:
        print("Grade F")


def Topper_Lower():

    result = []

    for student in Students:

        marks = student["marks"]

        if len(marks) == 0:
            continue

        average = sum(marks) / len(marks)

        result.append({
            "name": student["name"],
            "average": average
        })

    if not result:
        print("No student marks available!")
        return

    topper = max(result, key=lambda x: x["average"])
    lowest = min(result, key=lambda x: x["average"])

    print("Topper:", topper["name"], topper["average"])
    print("Lowest:", lowest["name"], lowest["average"])


def Print_Report():

    if not Students:
        print("No Students Available!")
        return

    print("=" * 75)
    print(" " * 25 + "STUDENT REPORT")
    print("=" * 75)

    print(
        f"{'ID':<5}{'Name':<12}{'Sub1':<8}{'Sub2':<8}"
        f"{'Sub3':<8}{'Total':<9}{'Average':<10}{'Grade'}"
    )

    print("-" * 75)

    for i, student in enumerate(Students, start=1):

        marks = student["marks"]

        if len(marks) != 3:
            print(f"{i:<5}{student['name']:<12}Incomplete marks")
            continue

        total = sum(marks)
        average = total / len(marks)

        if average >= 90:
            grade = "A"

        elif average >= 75:
            grade = "B"

        elif average >= 50:
            grade = "C"

        else:
            grade = "F"

        print(
            f"{i:<5}"
            f"{student['name']:<12}"
            f"{marks[0]:<8}"
            f"{marks[1]:<8}"
            f"{marks[2]:<8}"
            f"{total:<9}"
            f"{average:<10.2f}"
            f"{grade}"
        )

    print("=" * 75)


if __name__ == "__main__":
    Menu()
