from datetime import datetime

def add_reminder():
    name = input("Enter student name: ")
    app_no = input("Enter application number: ")
    document = input("Enter document name: ")
    date = input("Enter due date (DD-MM-YYYY): ")
    branch = input("Enter branch: ")

    file = open("admission.txt", "a")
    file.write(name + "," + app_no + "," + document + "," + date + "," + branch + "\n")
    file.close()

    print("Reminder added successfully!")


def view_reminders():
    file = open("admission.txt", "r")
    data = file.readlines()
    file.close()

    print("\n--- ALL STUDENTS ---")

    if len(data) == 0:
        print("No records found")
    else:
        for line in data:
            print(line.strip())
def view_overdue():
    from datetime import datetime

    today = datetime.today().date()

    print("\n--- OVERDUE REMINDERS ---")

    found = False

    with open("admission.txt", "r") as file:
        data = file.readlines()

        for line in data:
            details = line.strip().split(",")

            if len(details) < 5:
                continue

            due = datetime.strptime(
                details[3], "%d-%m-%Y"
            ).date()

            if due < today:
                print(details[0], "-", details[2], "- OVERDUE")
                found = True

    if not found:
        print("No overdue records found")

def check_upcoming():
    from datetime import date, timedelta

    today = date.today()
    n = int(input("Enter number of days: "))

    file = open("admission.txt", "r")

    print("\n--- UPCOMING DATES ---")

    for line in file:
        data = line.strip().split(",")

        if len(data) < 5:
            continue

        due = datetime.strptime(data[3], "%d-%m-%Y").date()

        if due < today:
            print(data[0], "-", data[2], "- OVERDUE")

        elif today <= due <= today + timedelta(days=n):
            print(data[0], "-", data[2], "- UPCOMING")

    file.close()


def sort_reminders():
    file = open("admission.txt", "r")
    records = file.readlines()
    file.close()

    records.sort(
        key=lambda x: datetime.strptime(
            x.strip().split(",")[3], "%d-%m-%Y"
        )
    )

    print("\n--- SORTED REMINDERS ---")

    for line in records:
        print(line.strip())