
import pandas as pd
from pathlib import Path
import math
import re

FILE = Path(__file__).with_name(
    "otc_medications_adult_pediatric.xlsx"
)


# Load Excel worksheets
def load_otc_data():
    medications = pd.read_excel(FILE, sheet_name="Medications")
    dosing = pd.read_excel(FILE, sheet_name="Dosing")
    warnings = pd.read_excel(FILE, sheet_name="Warnings")

    return medications, dosing, warnings


# Filter dosing by medication, age, and weight
def filter_dosing(dosing, medication_id, age, weight):

    medication_dosing = dosing[
        dosing["medication_id"] == medication_id
    ]

    age_dosing = medication_dosing[
        (medication_dosing["min_age"] <= age) &
        (medication_dosing["max_age"] >= age)
    ]

    weight_dosing = age_dosing[
        (
            age_dosing["min_weight_kg"].isna() |
            (age_dosing["min_weight_kg"] <= weight)
        ) &
        (
            age_dosing["max_weight_kg"].isna() |
            (age_dosing["max_weight_kg"] >= weight)
        )
    ]

    return weight_dosing


# Check potential interactions and warnings
def check_interactions(user, medication, warnings, medications):

    medication_id = medication["medication_id"]

    allergies = str(user.get("allergies", "")).lower()
    conditions = str(user.get("medical_conditions", "")).lower()

    current_medications = str(
        user.get("medications", [])
    ).lower()

    # Include known brand and ingredient names
    for _, product in medications.iterrows():
        brand = str(product["brand_name"]).lower()
        ingredient = str(product["active_ingredient"]).lower()

        if brand in current_medications:
            current_medications += " " + ingredient

    # Basic medication class recognition
    for drug in ["ibuprofen", "naproxen", "aspirin",
                 "advil", "aleve", "motrin"]:

        if drug in current_medications:
            current_medications += " nsaid"

        if drug in allergies:
            allergies += " nsaid"

    if "warfarin" in current_medications:
        current_medications += " anticoagulants"

    patient_information = (
        allergies + " " +
        conditions + " " +
        current_medications
    )

    medication_warnings = warnings[
        warnings["medication_id"] == medication_id
    ]

    flagged = False

    print("\n--- Potential Patient-Specific Conflicts ---")

    # Check allergy to the active ingredient
    ingredient = str(
        medication["active_ingredient"]
    ).lower()

    brand = str(medication["brand_name"]).lower()

    if ingredient in allergies or brand in allergies:
        print("WARNING: Possible medication allergy.")
        flagged = True

    # Check for duplicate medication ingredients
    if ingredient in current_medications:
        print("WARNING: Possible duplicate active ingredient.")
        flagged = True

    # Compare patient information to Excel warnings
    for _, warning in medication_warnings.iterrows():

        trigger = str(warning["trigger"]).lower()

        keywords = re.split(
            r";|/|\bor\b", trigger
        )

        for keyword in keywords:

            keyword = keyword.strip()

            if keyword.startswith("other "):
                keyword = keyword[6:]

            keyword = keyword.replace(" allergy", "")

            if keyword and keyword in patient_information:

                print(f"WARNING: {warning['trigger']}")
                print(warning["warning_message"])

                flagged = True
                break

    if not flagged:
        print("No keyword matches found in the database.")
        print("This does not establish medication safety.")

    # Display all stored warnings
    print("\n--- General Medication Warnings ---")

    for _, warning in medication_warnings.iterrows():
        print(f"- {warning['warning_message']}")

    return flagged


# Display dosing information for the selected medication
def display_dosing(medication, dosing, age, weight):

    medication_id = medication["medication_id"]

    matching_dose = filter_dosing(
        dosing, medication_id, age, weight
    )

    if len(matching_dose) != 1:
        print("\nNo unique dosing reference found")
        print("for this patient's age and weight.")
        print("Please consult a pharmacist.")
        return

    dose = matching_dose.iloc[0]

    print("\n--- Product Label Dosing Reference ---")
    print("Educational reference only.")

    print(
        f"Dose: {dose['dose_min']:g} - "
        f"{dose['dose_max']:g} {dose['dose_unit']}"
    )

    if pd.notna(dose["frequency_min_hours"]):
        print(
            f"Minimum interval: "
            f"{dose['frequency_min_hours']:g} hours"
        )

    if pd.notna(dose["frequency_max_hours"]):
        print(
            f"Maximum interval: "
            f"{dose['frequency_max_hours']:g} hours"
        )

    if pd.notna(dose["max_dose_24hr"]):
        print(
            f"Maximum amount in 24 hours: "
            f"{dose['max_dose_24hr']:g} {dose['dose_unit']}"
        )

    if pd.notna(dose["max_doses_24hr"]):
        print(
            f"Maximum administrations in 24 hours: "
            f"{dose['max_doses_24hr']:g}"
        )

    print(f"Directions: {dose['directions']}")
    print(f"Source: {dose['source']}")


# Main OTC lookup function
def lookup_otc(data, current_user):

    user = data["users"][current_user]

    name = user["name"]

    # Retrieve and validate patient information
    try:
        age = int(user["age"])
        weight = float(user["weight_kg"])

        if age < 0 or weight <= 0 or not math.isfinite(weight):
            raise ValueError

    except (ValueError, TypeError, KeyError):
        print("Invalid or missing patient age or weight.")
        return

    # Load Excel data
    try:
        medications, dosing, warnings = load_otc_data()

    except (FileNotFoundError, ValueError):
        print("Unable to read the OTC Excel database.")
        return

    # Display patient information
    print("\n=== OTC MEDICATION LOOKUP ===")
    print(f"Patient: {name}")
    print(f"Age: {age} years")
    print(f"Weight: {weight} kg")
    print(f"Allergies: {user.get('allergies', 'Unknown')}")
    print(f"Conditions: {user.get('medical_conditions', 'Unknown')}")

    while True:

        # Display medication menu
        print("\n--- Available OTC Medications ---")

        for i in range(len(medications)):

            medication = medications.iloc[i]

            print(
                f"{i + 1}. {medication['brand_name']} - "
                f"{medication['strength_mg']} mg "
                f"{medication['strength_basis']}"
            )

        print("0. Return to main menu")

        # Select medication
        choice = input("\nSelect a medication number: ").strip()

        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        choice = int(choice)

        if choice == 0:
            break

        if choice < 1 or choice > len(medications):
            print("Invalid medication selection.")
            continue

        selected_medication = medications.iloc[choice - 1]

        # Display general medication information
        print("\n================================")
        print(selected_medication["brand_name"])
        print("================================")

        print(
            f"Active ingredient: "
            f"{selected_medication['active_ingredient']}"
        )

        print(
            f"Strength: {selected_medication['strength_mg']} mg "
            f"{selected_medication['strength_basis']}"
        )

        print(
            f"Dosage form: "
            f"{selected_medication['dosage_form']}"
        )

        print(f"Uses: {selected_medication['indication']}")

        # Check patient-specific conflicts
        flagged = check_interactions(
            user,
            selected_medication,
            warnings,
            medications
        )

        # Withhold dosing reference if a conflict is flagged
        if flagged:
            print("\nPotential medication conflict detected.")
            print("Dosing reference withheld.")
            print("Please consult a pharmacist or doctor.")

        else:
            display_dosing(
                selected_medication,
                dosing,
                age,
                weight
            )

        print("\nThis is an educational medication reference.")
        print("Verify the exact product label with a pharmacist.")
        print("Not a complete allergy or interaction assessment.")
