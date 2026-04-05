from student_manager import StudentManager

class Menu:
    def __init__(self):
        self.manager = StudentManager()

    def display_menu(self):
        print("\nStudent Information System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter choice: ")

            if choice == "1":
                self.manager.add_student()

            elif choice == "2":
                self.manager.view_students()

            elif choice == "3":
                self.manager.update_student()

            elif choice == "4":
                self.manager.delete_student()

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice")