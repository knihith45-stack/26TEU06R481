
from remainder import *

while True:
    print("\nADMISSION REMINDER SYSTEM")
    print("1. Add Reminder")
    print("2. View Reminders")
    print("3. Check Upcoming Dates")
    print("4. View Overdue")
    print("5. Sort by Date")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_reminder()

    elif choice == 2:
        view_reminders()

    elif choice == 3:
        check_upcoming()

    elif choice == 4:
        view_overdue()

    elif choice == 5:
        sort_reminders()

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")    