from storage import load_data, save_data
from users import create_user, select_user, delete_user
from medications import (
    add_medication,
    list_medications,
    edit_medication,
    delete_medication
)
from reminders import show_reminders, start_reminders
from otc import lookup_otc
from drug_lookup import lookup_drug


def main():
    data = load_data()
    current_user = None

    start_reminders(data)

    while True:
        print('\n=== MEDICATION TRACKER ===')
        print('Current user:',
              data['users'][current_user]['name']
              if current_user else 'None')

        print('1. Create user')
        print('2. Select user')
        print('3. Add medication')
        print('4. View medications')
        print('5. Edit medication')
        print('6. Delete medication')
        print('7. View reminder schedule')
        print('8. OTC medication lookup')
        print('9. Online drug information lookup')
        print('10. Delete user')
        print('11. Quit')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            create_user(data)
            save_data(data)

        elif choice == '2':
            selected = select_user(data)

            if selected is not None:
                current_user = selected

        elif choice in ('3', '4', '5', '6', '7', '8'):

            if current_user is None:
                print('Please select a user first.')
                continue

            if choice == '3':
                add_medication(data, current_user)
                save_data(data)

            elif choice == '4':
                list_medications(data, current_user)

            elif choice == '5':
                edit_medication(data, current_user)
                save_data(data)

            elif choice == '6':
                delete_medication(data, current_user)
                save_data(data)

            elif choice == '7':
                show_reminders(data, current_user)

            elif choice == '8':
                lookup_otc(data, current_user)

        elif choice == '9':
            lookup_drug()

        elif choice == '10':
            deleted_user = delete_user(data)

            if deleted_user is not None:

                if current_user == deleted_user:
                    current_user = None

                save_data(data)

        elif choice == '11':
            print('Goodbye!')
            break

        else:
            print('Invalid option. Try again.')


if __name__ == '__main__':
    main()