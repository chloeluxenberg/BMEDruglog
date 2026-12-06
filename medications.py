from uuid import uuid4


def add_medication(data, user_id):
    name = input('Medication name: ').strip()
    if not name:
        print('Medication name cannot be empty.')
        return
    dose = input('Dose as written on prescription/label: ').strip()
    times_text = input('Reminder times (HH:MM, separated by commas): ')
    times = [part.strip() for part in times_text.split(',') if part.strip()]
    from datetime import datetime
    try:
        for scheduled_time in times:
            datetime.strptime(scheduled_time, '%H:%M')
    except ValueError:
        print('Invalid time. Use 24-hour HH:MM, e.g. 08:00, 20:00.')
        return
    medication = {'id': uuid4().hex[:8], 'name': name, 'dose': dose, 'times': times, 'active': True}
    data['users'][user_id]['medications'].append(medication)
    print('Medication added.')


def list_medications(data, user_id):
    medications = data['users'][user_id]['medications']
    if not medications:
        print('No medications saved for this user.')
        return
    for med in medications:
        print(f'{med["name"]} | Dose: {med["dose"]} | Times: {", ".join(med["times"]) or "none"}')
def delete_medication(data, user_id):
    medications = data['users'][user_id]['medications']

    if not medications:
        print("No medications saved for this user.")
        return

    print("\n=== DELETE MEDICATION ===")

    for i, med in enumerate(medications, start=1):
        print(f"{i}. {med['name']} | Dose: {med['dose']}")

    try:
        choice = int(input("Select a medication to delete (0 to cancel): "))

        if choice == 0:
            return

        if not 1 <= choice <= len(medications):
            print("Invalid selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    med = medications[choice - 1]

    confirm = input(
        f"Are you sure you want to delete {med['name']}? (y/n): "
    ).strip().lower()

    if confirm == 'y':
        medications.pop(choice - 1)
        print("Medication deleted successfully.")
    else:
        print("Deletion cancelled.")
def edit_medication(data, user_id):
    from datetime import datetime

    medications = data['users'][user_id]['medications']

    if not medications:
        print("No medications saved for this user.")
        return

    print("\n=== EDIT MEDICATION ===")

    for i, med in enumerate(medications, start=1):
        print(f"{i}. {med['name']} | Dose: {med['dose']}")

    try:
        choice = int(input("Select a medication to edit (0 to cancel): "))

        if choice == 0:
            return

        if not 1 <= choice <= len(medications):
            print("Invalid selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    med = medications[choice - 1]

    print("\nPress Enter to keep the current value.")

    new_name = input(
        f"Medication name [{med['name']}]: "
    ).strip()

    new_dose = input(
        f"Dose [{med['dose']}]: "
    ).strip()

    new_times = input(
        f"Reminder times [{', '.join(med['times'])}]: "
    ).strip()

    times = med['times']

    if new_times:
        times = [
            part.strip()
            for part in new_times.split(',')
            if part.strip()
        ]

        try:
            for scheduled_time in times:
                datetime.strptime(scheduled_time, '%H:%M')

        except ValueError:
            print("Invalid time. Use HH:MM format.")
            print("No changes were saved.")
            return

    current_status = "yes" if med['active'] else "no"

    new_status = input(
        f"Medication reminders active? [{current_status}] (y/n): "
    ).strip().lower()

    if new_status not in ('', 'y', 'n'):
        print("Invalid status. No changes were saved.")
        return

    updated_med = med.copy()

    if new_name:
        updated_med['name'] = new_name

    if new_dose:
        updated_med['dose'] = new_dose

    updated_med['times'] = times

    if new_status == 'y':
        updated_med['active'] = True
    elif new_status == 'n':
        updated_med['active'] = False

    medications[choice - 1] = updated_med

    print("Medication updated successfully.")