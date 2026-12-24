students = []


def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    mark_text = input("Enter mark (0-100): ").strip()
    if not mark_text:
        print("Mark cannot be empty.")
        return
    try:
        mark = float(mark_text)
    except ValueError:
        print(f"'{mark_text}' is not a number.")
        return
    if not 0 <= mark <= 100:
        print("Mark must be between 0 and 100.")
        return

    if mark.is_integer():
        mark = int(mark)

    grade = get_grade(mark)
    students.append({"name": name, "mark": mark, "grade": grade})
    print(f"Added {name}: {mark} ({grade})")


def show_results():
    if not students:
        print("No students added yet.")
        return

    print(f"\n{'Name':<20}{'Mark':>6}  {'Grade':^5}")
    print("-" * 33)
    marks = []
    for s in students:
        print(f"{s['name']:<20}{s['mark']:>6}  {s['grade']:^5}")
        marks.append(s["mark"])

    avg = sum(marks) / len(marks)
    print(f"\nAverage: {avg:.1f}    Highest: {max(marks)}    Lowest: {min(marks)}")


try:
    while True:
        print("\n--- Grade Manager ---")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")
        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter 1, 2 or 3.")
except (KeyboardInterrupt, EOFError):
    print("\nGoodbye!")
