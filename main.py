"""
============================================================
            STUDENT MANAGEMENT SYSTEM
============================================================

Developer : Harsh Bhanarkar
Internship: Synent Technologies

Description:
Manage student records using a JSON database.

============================================================
"""

from modules.menu import (
    display_header,
    display_main_menu,
    display_about,
    display_exit
)

from modules.student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from modules.utils import press_enter


def main():

    while True:

        display_header()
        display_main_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()
            press_enter()

        elif choice == "2":
            view_students()
            press_enter()

        elif choice == "3":
            search_student()
            press_enter()

        elif choice == "4":
            update_student()
            press_enter()

        elif choice == "5":
            delete_student()
            press_enter()

        elif choice == "6":
            display_about()
            press_enter()

        elif choice == "7":
            display_exit()
            break

        else:
            print("\nInvalid choice!")
            press_enter()


if __name__ == "__main__":
    main()