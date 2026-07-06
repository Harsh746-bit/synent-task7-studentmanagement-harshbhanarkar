"""
============================================================
            STUDENT MANAGEMENT SYSTEM
============================================================

Developer : Harsh Bhanarkar
Internship: Synent Technologies

Description:
Displays the application menus.

============================================================
"""


def display_header():
    """Display application header."""

    print("\n" + "=" * 60)
    print("          STUDENT MANAGEMENT SYSTEM")
    print("=" * 60)
    print(" Manage Student Records Efficiently")
    print("=" * 60)


def display_main_menu():
    """Display the main menu."""

    print("\nMain Menu")
    print("-" * 25)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. About")
    print("7. Exit")


def display_about():
    """Display project information."""

    print("\nProject Information")
    print("-" * 25)
    print("Project    : Student Management System")
    print("Developer  : Harsh Bhanarkar")
    print("Internship : Synent Technologies")
    print("Language   : Python")
    print("Version    : 1.0")


def display_exit():
    """Display exit message."""

    print("\nThank you for using Student Management System.")
    print("Goodbye!")