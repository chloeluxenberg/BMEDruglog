import uuid
from storage import load_data, save_data

def create_user(data):

    print("\n ---Create new user ---")
    name = input('Enter new user name: ')
    age=input('Enter new user age: ')
    weight=input('Enter new user weight in kg: ')
    allergies=input('Enter new user allergies: (write N/A if you do not have any) ')
    conditions=input('Enter new user medical conditions: (write N/A if you do not have any) ')
    if not name:
        print('Name cannot be empty.')
        return
    if not age:
        print("Age cannot be empty.")
        return
    if not weight:
        print("Weight cannot be empty.")
        return
    if not allergies:
        print("Allergies cannot be empty. Please right N/A if you do not have allergies")
        return
    if not conditions:
        print("Conditions cannot be empty. Please right N/A if you do not have conditions")
        return

    user_id = str(uuid.uuid4())

    new_user = {
            "name": name,
            "age": age,
            "weight_kg": weight,
            "allergies": [
                a.strip() for a in allergies.split(",")
                if a.strip()
            ],
            "medical_conditions": conditions,
            "medications": []
        }

    data["users"][user_id] = new_user

    save_data(data)

    print(f"\nUser {name} created successfully!")



def select_user(data):
    if not data["users"]:
        print("No users yet. Create one first.")
        return None

    print("\n--- Select User ---")

    user_ids = list(data["users"].keys())

    for i, user_id in enumerate(user_ids, start=1):
        name = data["users"][user_id]["name"]
        print(f"{i}. {name}")

    choice = input("Enter user number: ").strip()

    if not choice.isdigit():
        print("Please enter a valid number.")
        return None

    choice = int(choice)

    if choice < 1 or choice > len(user_ids):
        print("User not found.")
        return None

    selected_id = user_ids[choice - 1]

    print(
        f"Selected user: "
        f"{data['users'][selected_id]['name']}"
    )

    return selected_id


def delete_user(data):
    if not data["users"]:
        print("No users available to delete.")
        return None

    user_ids = list(data["users"].keys())

    print("\nSelect a user to delete:")

    for i, user_id in enumerate(user_ids, start=1):
        print(f"{i}. {data['users'][user_id]['name']}")

    try:
        choice = int(input("Enter user number: "))

        if choice < 1 or choice > len(user_ids):
            print("Invalid selection.")
            return None

    except ValueError:
        print("Please enter a valid number.")
        return None

    user_id = user_ids[choice - 1]
    name = data["users"][user_id]["name"]

    confirm = input(f"Are you sure you want to delete {name}? (y/n): ")

    if confirm.lower() == "y":
        del data["users"][user_id]
        print(f"{name} has been deleted.")
        return user_id

    else:
        print("Deletion cancelled.")
        return None

def create_user_gui(data, name, age, weight, allergies, conditions):

    user_id = str(uuid.uuid4())

    new_user = {
        "name": name.strip(),
        "age": age.strip(),
        "weight_kg": weight.strip(),
        "allergies": [
            a.strip() for a in allergies.split(",")
            if a.strip()
        ],
        "medical_conditions": conditions.strip(),
        "medications": []
    }

    data["users"][user_id] = new_user

    save_data(data)

    return user_id


def delete_user_gui(data, user_id):

    if user_id not in data["users"]:
        return False

    del data["users"][user_id]

    save_data(data)

    return True

