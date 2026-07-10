def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    with open("attendance.txt", "a") as f:
        f.write(f"{roll},{name},0,0\n")
    print("Student added successfully")


def mark_attendance():
    roll = input("Enter Roll Number: ")
    status = input("Present/Absent (P/A): ").upper()

    lines = []
    found = False

    with open("attendance.txt", "r") as f:
        lines = f.readlines()

    with open("attendance.txt", "w") as f:
        for line in lines:
            data = line.strip().split(",")
            if data[0] == roll:
                found = True
                total = int(data[3]) + 1
                present = int(data[2])
                if status == "P":
                    present += 1
                f.write(f"{data[0]},{data[1]},{present},{total}\n")
            else:
                f.write(line)

    if found:
        print("Attendance marked")
    else:
        print("Student not found")


def view_attendance():
    print("\nRoll  Name  Present  Total  Percentage")
    with open("attendance.txt", "r") as f:
      
        for line in f:
            data = line.strip().split(",")
            present = int(data[2])
            total = int(data[3])
            percent = (present / total * 100) if total > 0 else 0
            print(data[0], data[1], present, total, f"{percent:.2f}%")


while True:
    print("\n--- Attendance Management System ---")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        mark_attendance()
    elif choice == "3":
        view_attendance()
    elif choice == "4":
        print("Exiting program")
        break
    else:
        print("Invalid choice")
