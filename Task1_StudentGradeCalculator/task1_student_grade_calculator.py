def get_grade(average):
    if average >= 90:
        return "O"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

def get_valid_marks(subject_number):
    while True:
        try:
            marks = float(input(f"Enter marks for subject {subject_number}: "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Error! Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def get_valid_subject_count():
    while True:
        try:
            n = int(input("Enter number of subjects: "))
            if n >= 1:
                return n
            else:
                print("Error! Number of subjects must be at least 1.")
        except ValueError:
            print("Invalid input! Please enter a whole number.")

def main():
    print("----- Student Grade Calculator -----")
    num_subjects = get_valid_subject_count()
    marks_list = []
    for i in range(1, num_subjects + 1):
        marks_list.append(get_valid_marks(i))
    total = sum(marks_list)
    average = total / num_subjects
    grade = get_grade(average)
    print(f"\nTotal Marks: {total}")
    print(f"Average Marks: {average:.1f}")
    print(f"Grade: {grade}")

if __name__ == "__main__":
    main()
