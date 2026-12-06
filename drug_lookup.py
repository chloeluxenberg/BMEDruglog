import requests
import textwrap

FDA_URL = "https://api.fda.gov/drug/label.json"


def get_drug_information(drug_name):
    search = (
        f'openfda.brand_name:"{drug_name}" OR '
        f'openfda.generic_name:"{drug_name}"'
    )

    params = {
        "search": search,
        "limit": 1
    }

    try:
        response = requests.get(
            FDA_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("No information found for this medication.")
            return None

        response.raise_for_status()

        data = response.json()
        results = data.get("results", [])

        if not results:
            print("No drug information available.")
            return None

        return results[0], response.url

    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")

    except requests.exceptions.RequestException as e:
        print(f"Unable to retrieve drug information: {e}")

    except ValueError:
        print("Unable to process the information received.")

    return None


def display_information(drug_data, category, title):
    print(f"\n=== {title.upper()} ===")

    information = drug_data.get(category, [])

    if not information:
        print("Information not available in this drug label.")
        return

    full_text = " ".join(information)

    # Extract a short excerpt from the retrieved information
    short_text = textwrap.shorten(
        full_text,
        width=400,
        placeholder="..."
    )

    print(textwrap.fill(short_text, width=80))

    if len(full_text) > len(short_text):
        view_full = input(
            "\nView full information? (y/n): "
        ).strip().lower()

        if view_full == "y":
            print("\n" + textwrap.fill(full_text, width=80))


def lookup_drug():
    print("\n=== ONLINE DRUG LOOKUP ===")

    drug_name = input("Enter medication name: ").strip()

    if not drug_name:
        print("Medication name cannot be empty.")
        return

    if not all(
        char.isalnum() or char in " -+()."
        for char in drug_name
    ):
        print("Please enter a valid medication name.")
        return

    print("\nSearching FDA database...")

    result = get_drug_information(drug_name)

    if result is None:
        return

    drug_data, source_url = result

    drug_details = drug_data.get("openfda", {})

    brand = drug_details.get("brand_name", ["Unknown"])[0]
    generic = drug_details.get("generic_name", ["Unknown"])[0]

    print(f"\nBrand name: {brand}")
    print(f"Generic name: {generic}")

    print("\nSelect information to retrieve:")
    print("1. Adverse reactions")
    print("2. Drug interactions")
    print("3. Warnings")
    print("4. Contraindications")
    print("5. All information")
    print("6. Return to main menu")

    choice = input("Choose an option: ").strip()

    categories = {
        "1": ("adverse_reactions", "Adverse Reactions"),
        "2": ("drug_interactions", "Drug Interactions"),
        "3": ("warnings", "Warnings"),
        "4": ("contraindications", "Contraindications")
    }

    if choice in categories:
        category, title = categories[choice]
        display_information(drug_data, category, title)

    elif choice == "5":
        for category, title in categories.values():
            display_information(drug_data, category, title)

    elif choice == "6":
        return

    else:
        print("Invalid selection.")
        return

    print("\nSource: FDA Drug Labeling Database")
    print(source_url)

    print(
        "\nInformation is an excerpt from one drug label "
        "and may not include all risks or interactions. "
        "Consult a healthcare professional before making "
        "medication decisions."
    )