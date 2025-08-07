class StudentGradebook:

    def __init__(self):
        self.gradebook = {}

    def view_all_students(self):
        if not self.gradebook:
            print("no students exist")
        else:
            print("student records are->")
            for student_name, marks_dict in self.gradebook.items():
                print(f"{student_name}")
                if marks_dict:
                    for subject_name, subject_mark in marks_dict.items():
                        print(f"  {subject_name}: {subject_mark}")
                else:
                    print("no student records added yet")

    def add_new_student(self, student_name, marks_dict):
        print('marks_dict should be like {"english":30,"maths":40}')
        try:
            if not student_name or not isinstance(student_name, str) or not student_name.strip():
                raise ValueError("student_name should be non-empty string")
            elif not isinstance(marks_dict, dict):
                raise ValueError("marks_dict should be a dictionary")
            
            # validate grades on marks_dict
            for subject_name, subject_mark in marks_dict.items():
                if not isinstance(subject_name, str) or not subject_name.strip():
                    raise ValueError("subject should be a string and non-empty")
                if not isinstance(subject_mark, (int, float)) or not (0 <= subject_mark <= 100):
                    raise ValueError("grades must be between 0 and 100")
            
            # check if the student already exists
            if student_name in self.gradebook:
                print(f"Student '{student_name}' already exists. Use update option.")
            else:
                self.gradebook[student_name] = marks_dict
                print(f"Student '{student_name}' added successfully with subjects: {marks_dict}")
        except ValueError as e:
            print(f"Error: {e}")

    def add_update_subject_grade(self, student_name, subject_name, grade):
        # adds or updates subject grade for a given student
        try:
            if student_name not in self.gradebook:
                print(f"Student '{student_name}' not found.")
                return
            if not isinstance(subject_name, str) or not subject_name.strip():
                raise ValueError("Subject name must be a non-empty string.")
            grade = float(grade)
            if grade < 0 or grade > 100:
                raise ValueError("Grade must be between 0 and 100.")
            
            self.gradebook[student_name][subject_name] = grade
            print(f"Subject '{subject_name}' for student '{student_name}' updated to {grade}.")
        except ValueError as e:
            print(f"Error: {e}")

    def remove_student(self, student_name):
        if student_name in self.gradebook:
            del self.gradebook[student_name]
            print(f"Student '{student_name}' removed successfully")
        else:
            print(f"Student '{student_name}' not found")

    def calculate_average_grade(self, student_name):
        if student_name not in self.gradebook:
            print(f"Student '{student_name}' not found.")
            return
        marks_dict = self.gradebook[student_name]
        if not marks_dict:
            print("no students marks list is found for the particular student")
            return
        avg_grade = sum(marks_dict.values()) / len(marks_dict)
        print(f"Average grade for student '{student_name}': {avg_grade:.2f}")
       
#menu driven interface

def main():
    manager=StudentGradebook()
    print("\n--- Student Gradebook Manager ---")
    print("1. View All Records")
    print("2. Add New Student")
    print("3. Add/Update Subject Grade")
    print("4. Remove Student")
    print("5. Calculate Average Grade")
    print("6. Exit")
    choice = input("enter your choice from 1-6")
    while True:
        if choice == "1":
            manager.view_all_students()
        elif choice == "2":
            name = input("Enter student name: ")
            marks = {}
            add_subjects = input("Do you want to add subjects now? (y/n): ").lower()
            if add_subjects == 'y':
                while True:
                    subject = input("Enter subject name (or 'done' to finish): ")
                    if subject.lower() == 'done':
                        break
                    try:
                        grade = float(input(f"Enter grade for {subject}: "))
                        if 0 <= grade <= 100:
                            marks[subject] = grade
                        else:
                            print("Grade must be between 0 and 100.")
                    except ValueError:
                        print("Invalid input. Grade must be a number.")
            manager.add_new_student(name, marks)
        elif choice == "3":
            name = input("Enter student name: ")
            subject = input("Enter subject name: ")
            grade = input("Enter grade: ")
            manager.add_update_subject_grade(name, subject, grade)
        elif choice == "4":
            name = input("Enter student name to remove: ")
            manager.remove_student(name)
        elif choice == "5":
            name = input("Enter student name: ")
            manager.calculate_average_grade(name)
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
        choice = input("enter your choice from 1-6")
if __name__ == "__main__":
    main()