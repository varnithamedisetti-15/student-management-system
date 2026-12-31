
students = [
    {"id": "STU101", "name": "Megana Medisetti", "age": 63, "place": "Kesavaram", "course": "Python"},
    {"id": "STU102", "name": "Neelima Penumallu", "age": 19, "place": "Tuni", "course": "AI"},
    {"id": "STU103", "name": "Maha Lakshmi", "age": 20, "place": "Vizag", "course": "ML"},
    {"id": "STU104", "name": "Rajitha", "age": 19, "place": "Kakinada", "course": "CS"},
    {"id": "STU105", "name": "Punyavathi", "age": 18, "place": "Rajamundry", "course": "FS"},
    {"id": "STU106", "name": "Varnitha", "age": 45, "place": "Anakapalle", "course": "Java"},
    {"id": "STU107", "name": "Prasanna", "age": 17, "place": "Chitoor", "course": "DS"},
    {"id": "STU108", "name": "Navya", "age": 18, "place": "Vijayawada", "course": "CA"},
    {"id": "STU109", "name": "Sasi Kala", "age": 17, "place": "Amaravathi", "course": "C++"},
    {"id": "STU110", "name": "Unknown", "age": 18, "place": "USA", "course": "C"}
]

filename = "student_data.txt"
next_id = 111


# VALIDATION FUNCTIONS
def valid_name(name):
    return bool(name) and name.replace(" ", "").isalpha()


def valid_place(place):
    return bool(place) and place.replace(" ", "").isalpha()


def valid_course(course):
    return bool(course) and all(
        ch.isalpha() or ch.isspace() or ch in "+#"
        for ch in course
    )


# SAVE STUDENT DATA
def save_data():
    try:
        with open(filename, "w") as file:
            for s in students:
                file.write(
                    s["id"] + "|" + s["name"] + "|" +
                    str(s["age"]) + "|" + s["place"] + "|" +
                    s["course"] + "\n"
                )
    except OSError:
        print("Unable to save student data!")


# LOAD STUDENT DATA
def load_data():
    global next_id

    try:
        with open(filename, "r") as file:
            loaded_students = []

            for line in file:
                data = line.strip().split("|")

                if len(data) == 5:
                    try:
                        if not data[0].startswith("STU"):
                            continue

                        number = int(data[0][3:])
                        age = int(data[2])

                        if number <= 0 or age <= 0:
                            continue

                        student = {
                            "id": data[0],
                            "name": data[1],
                            "age": age,
                            "place": data[3],
                            "course": data[4]
                        }

                        loaded_students.append(student)

                        if number >= next_id:
                            next_id = number + 1

                    except ValueError:
                        print("Invalid record skipped!")

            # MERGE RECORDS WITHOUT DUPLICATE IDs
            existing_ids = {s["id"] for s in students}

            for s in loaded_students:
                if s["id"] not in existing_ids:
                    students.append(s)
                    existing_ids.add(s["id"])

            save_data()

    except FileNotFoundError:
        save_data()

    except OSError:
        print("Unable to read student data!")


# INSERT STUDENT
def insert_student():
    global next_id

    print("\n*************** INSERT STUDENT ***************")

    name = input("Enter Your Name: ").strip()

    if not valid_name(name):
        print("Invalid Name! Please Enter Characters Only!")
        return

    age = input("Enter your Age: ").strip()

    if not age.isdigit() or int(age) <= 0:
        print("Please Enter Valid Age!")
        return

    place = input("Enter Place: ").strip()

    if not valid_place(place):
        print("Invalid Place! Please Enter Characters Only!")
        return

    course = input("Enter Course: ").strip()

    if not valid_course(course):
        print("Invalid Course! Please Enter Characters Only!")
        return

    student_id = "STU" + str(next_id)

    student = {
        "id": student_id,
        "name": name.title(),
        "age": int(age),
        "place": place.title(),
        "course": course.title()
    }

    students.append(student)
    next_id += 1

    save_data()

    print("\nStudent Inserted Successfully!")
    print("Generated Student ID:", student_id)


# SELECT STUDENT
def select_student():
    print("\n********** SELECT STUDENT DETAILS **********")

    sid = input("Enter Student ID: ").strip().upper()

    if not sid.startswith("STU") or not sid[3:].isdigit():
        print("Please Enter Correct Student ID!")
        return

    for s in students:
        if s["id"] == sid:
            print("\n========== STUDENT DETAILS ==========")
            print("Student ID :", s["id"])
            print("Name       :", s["name"])
            print("Age        :", s["age"])
            print("Place      :", s["place"])
            print("Course     :", s["course"])
            print("=====================================")
            return

    print("Please Enter Correct Student ID!")


# DISPLAY ALL STUDENTS
def display_students():

    print("\n*************** ALL STUDENTS DETAILS ***************")

    if len(students) == 0:
        print("No Student Records Found!")
        return

    print("-" * 85)

    print("{:<10} {:<22} {:<8} {:<15} {:<25}".format(
        "ID", "NAME", "AGE", "PLACE", "COURSE"
    ))

    print("-" * 85)

    for s in students:
        print("{:<10} {:<22} {:<8} {:<15} {:<25}".format(
            s["id"],
            s["name"],
            s["age"],
            s["place"],
            s["course"]
        ))

    print("-" * 85)
    print("Total Students:", len(students))
    print("=" * 85)


# UPDATE STUDENT
def update_student():
    print("\n*************** UPDATE STUDENT ***************")

    sid = input("Enter Student ID: ").strip().upper()

    if not sid.startswith("STU") or not sid[3:].isdigit():
        print("Please Enter Correct Student ID!")
        return

    for s in students:
        if s["id"] == sid:

            print("\nStudent Found!")
            print("Press Enter to Keep Old Details.")

            name = input("Enter New Name: ").strip()

            if name and not valid_name(name):
                print("Invalid Name! Please Enter Characters Only!")
                return

            age = input("Enter New Age: ").strip()

            if age and (not age.isdigit() or int(age) <= 0):
                print("Please Enter Valid Age!")
                return

            place = input("Enter New Place: ").strip()

            if place and not valid_place(place):
                print("Invalid Place! Please Enter Characters Only!")
                return

            course = input("Enter New Course: ").strip()

            if course and not valid_course(course):
                print("Invalid Course! Please Enter Characters Only!")
                return

            if name:
                s["name"] = name.title()

            if age:
                s["age"] = int(age)

            if place:
                s["place"] = place.title()

            if course:
                s["course"] = course.title()

            save_data()

            print("\nStudent Updated Successfully!")
            return

    print("Please Enter Correct Student ID!")


# DELETE STUDENT
def delete_student():
    print("\n*************** DELETE STUDENT ***************")

    sid = input("Enter Student ID: ").strip().upper()

    if not sid.startswith("STU") or not sid[3:].isdigit():
        print("Please Enter Correct Student ID!")
        return

    for s in students:
        if s["id"] == sid:

            print("\nStudent Found:", s["name"])

            confirm = input(
                "Are You Sure You Want To Delete? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                students.remove(s)
                save_data()
                print("\nStudent Deleted Successfully!")
            else:
                print("\nDelete Operation Cancelled!")

            return

    print("Please Enter Correct Student ID!")


# MAIN MENU
def main():

    load_data()

    while True:

        print("\n======================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("======================================")

        print("\n1. INSERT STUDENT")
        print("2. UPDATE STUDENT")
        print("3. DELETE STUDENT")
        print("4. SELECT STUDENT DATA")
        print("5. DISPLAY ALL STUDENTS")
        print("6. EXIT")

        print("======================================")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            insert_student()

        elif choice == "2":
            update_student()

        elif choice == "3":
            delete_student()

        elif choice == "4":
            select_student()

        elif choice == "5":
            display_students()

        elif choice == "6":
            print("\n======================================")
            print(" THANK YOU FOR USING STUDENT MANAGEMENT")
            print("======================================")
            print("Application Closed Successfully!")
            break

        else:
            print("\nInvalid Choice! Please Try Again!")


main()
