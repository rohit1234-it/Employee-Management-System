from attendance import add_attendance, view_attendance, att_summary

def admin():
    while True:
        print("\n============== ADMIN DASHBOARD ==============")
        print("1. Add Attendance")
        print("2. View Attendance")
        print("3. Attendance Summary")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_attendance()
        elif choice == "2":
            view_attendance()
        elif choice == "3":
            att_summary()
        elif choice == "4":
            print("Logged out")
            break
        else:
            print(" Invalid choice")
