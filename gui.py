import customtkinter as ctk
import math

from tkinter import messagebox
from storage import load_data
from users import create_user_gui, delete_user_gui

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class MedicationTrackerApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.data = load_data()
        self.current_user = None
        self.user_map = {}

        self.title("Medication Tracker")
        self.geometry("1100x700")
        self.minsize(900,600)


        self.configure(fg_color='#F1F5f9')

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_dashboard()
    def create_sidebar(self):
        self.sidebar=ctk.CTkFrame(
            self,
            width=230,
            corner_radius=0,
            fg_color='#183B4E'

        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew",
        )
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="Medication\nTracker",
            font=("Arial",23,"bold"),
            text_color=("white")
        ).pack(pady=(35,30))

        buttons=[
            "Dashboard",
            "Manage Users",
            "My Medications",
            "Reminder Schedule",
            "OTC Lookup",
            "Online Drug Lookup"
        ]

        for name in buttons:
            ctk.CTkButton(
                self.sidebar,
                text=name,
                height=45,
                corner_radius=8,
                fg_color="transparent",
                hover_color="#28576D",
                text_color="white",
                anchor="w",
                font=("Arial", 15),
                command=lambda n=name:self.navigate(n)
            ).pack(
                padx=15,
                pady=5,
                fill="x"
            )

        ctk.CTkButton(
            self.sidebar,
            text="Exit Application",
            fg_color= "#A94442",
            hover_color="#843534",
            height=40,
            command=self.destroy

        ).pack(
            side="bottom",
            padx=20,
            pady=25,
            fill="x"
        )
    def create_dashboard(self):
        self.dashboard=ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.dashboard.grid(
            row=0,
            column=1,
            padx=30,
            pady=30,
            sticky="nsew",

        )

        ctk.CTkLabel(
            self.dashboard,
            text="Dashboard",
            font=("Arial",32,"bold"),
            text_color="#183B4E"

        ).pack(anchor="w")

        ctk.CTkLabel(
            self.dashboard,
            text="Manage your medications and reminders",
            font=("Arial",15),
            text_color="#64748B"
        ).pack(anchor="w",pady=(0,25))

        #User selection code

        user_frame= ctk.CTkFrame(
            self.dashboard,
            fg_color="white",
            corner_radius=12
        )

        user_frame.pack(fill="x",pady=(0,20))

        ctk.CTkLabel(
            user_frame,
            text="Current User",
            font=("Arial",17,"bold")
        ).pack(anchor='w',padx=20,pady=(15,5))

        self.user_dropdown = ctk.CTkOptionMenu(
            user_frame,
            values=["No user selected"],
            width=250,
            fg_color="#387C83",
            button_color="#306A70",
            command=self.select_gui_user
        )

        self.user_dropdown.pack(
            anchor="w",
            padx=20,
            pady=(0, 20)
        )

        self.refresh_users()

        #Dashboard

        cards_frame= ctk.CTkFrame(
            self.dashboard,
            fg_color="transparent"
        )

        cards_frame.pack(fill="x", pady=5)

        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)

        cards = [
            (
                "My Medications",
                "Add, edit and delete medications"
            ),
            (
                "Reminder Schedule",
                "View scheduled medication reminders"
            ),
            (
                "OTC Lookup",
                "Find OTC dosing and interaction information"
            ),
            (
                "Online Drug Lookup",
                "Retrieve FDA drug information"
            )
        ]

        for i, (title, description) in enumerate(cards):
            self.create_card(
                cards_frame,
                title,
                description,
                i // 2,
                i % 2
            )

        self.status_label = ctk.CTkLabel(
            self.dashboard,
            text="Reminder monitoring: Not connected",
            font=("Arial", 13),
            text_color="#64748B"
        )

        self.status_label.pack(
            anchor="w",
            pady=20
        )

    def create_card(self, parent, title, description, row, column):

        card = ctk.CTkFrame(
            parent,
            fg_color="white",
            corner_radius=12
        )

        card.grid(
            row=row,
            column=column,
            padx=8,
            pady=8,
            sticky="nsew"
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 19, "bold"),
            text_color="#183B4E"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            card,
            text=description,
            font=("Arial", 13),
            text_color="#64748B",
            wraplength=270,
            justify="left"
        ).pack(anchor="w", padx=20, pady=5)

        ctk.CTkButton(
            card,
            text="Open",
            fg_color="#387C83",
            hover_color="#306A70",
            command=lambda: self.navigate(title)
        ).pack(anchor="w", padx=20, pady=(10, 20))

    def navigate(self, page):

        if page == "Dashboard":

            self.dashboard.destroy()

            self.create_dashboard()

        elif page == "Manage Users":

            self.show_manage_users()

        else:

            messagebox.showinfo(
                "Coming Soon",
                f"{page} has not been connected yet.",
                parent=self
            )
    def refresh_users(self):

        self.user_map = {}

        for i, (user_id, user) in enumerate(
            self.data["users"].items(), start=1
        ):

            display_name = f"{i}. {user['name']}"

            self.user_map[display_name] = user_id

        options = ["No user selected"] + list(self.user_map.keys())

        self.user_dropdown.configure(values=options)

        selected_name = "No user selected"

        for name, user_id in self.user_map.items():

            if user_id == self.current_user:
                selected_name = name
                break

        self.user_dropdown.set(selected_name)


    def select_gui_user(self, selected_name):

        self.current_user = self.user_map.get(selected_name)

        if self.current_user is not None:

            name = self.data["users"][self.current_user]["name"]

            print(f"Selected user: {name}")

    def show_manage_users(self):

        self.dashboard.destroy()

        self.dashboard = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )

        self.dashboard.grid(
            row=0,
            column=1,
            padx=30,
            pady=30,
            sticky="nsew"
        )

        ctk.CTkLabel(
            self.dashboard,
            text="Manage Users",
            font=("Arial", 32, "bold"),
            text_color="#183B4E"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.dashboard,
            text="Create and manage user profiles",
            font=("Arial", 15),
            text_color="#64748B"
        ).pack(anchor="w", pady=(0, 20))

        # Create user section

        form = ctk.CTkFrame(
            self.dashboard,
            fg_color="white",
            corner_radius=12
        )

        form.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            form,
            text="Create New User",
            font=("Arial", 20, "bold"),
            text_color="#183B4E"
        ).pack(anchor="w", padx=20, pady=15)

        fields = [
            ("Name", "Enter full name"),
            ("Age", "Enter age in years"),
            ("Weight", "Enter weight in kg"),
            ("Allergies", "Separate with commas or enter N/A"),
            ("Conditions", "Enter medical conditions or N/A")
        ]

        self.user_entries = {}

        for field, placeholder in fields:
            ctk.CTkLabel(
                form,
                text=field,
                font=("Arial", 14, "bold")
            ).pack(anchor="w", padx=20, pady=(8, 2))

            entry = ctk.CTkEntry(
                form,
                placeholder_text=placeholder,
                height=35
            )

            entry.pack(
                fill="x",
                padx=20,
                pady=(0, 5)
            )

            self.user_entries[field] = entry

        ctk.CTkButton(
            form,
            text="Create User",
            fg_color="#387C83",
            hover_color="#306A70",
            height=40,
            command=self.submit_new_user
        ).pack(anchor="w", padx=20, pady=20)

        # Existing users section

        existing_frame = ctk.CTkFrame(
            self.dashboard,
            fg_color="white",
            corner_radius=12
        )

        existing_frame.pack(fill="x", pady=10)

        ctk.CTkLabel(
            existing_frame,
            text="Existing Users",
            font=("Arial", 20, "bold"),
            text_color="#183B4E"
        ).pack(anchor="w", padx=20, pady=15)

        if not self.data["users"]:
            ctk.CTkLabel(
                existing_frame,
                text="No users have been created yet."
            ).pack(padx=20, pady=15)

        for user_id, user in self.data["users"].items():
            row = ctk.CTkFrame(
                existing_frame,
                fg_color="#F1F5F9"
            )

            row.pack(fill="x", padx=20, pady=5)

            ctk.CTkLabel(
                row,
                text=user["name"],
                font=("Arial", 15, "bold")
            ).pack(side="left", padx=15, pady=12)

            ctk.CTkButton(
                row,
                text="Delete",
                width=80,
                fg_color="#A94442",
                hover_color="#843534",
                command=lambda uid=user_id: self.remove_user(uid)
            ).pack(side="right", padx=10)

            ctk.CTkButton(
                row,
                text="Select",
                width=80,
                fg_color="#387C83",
                hover_color="#306A70",
                command=lambda uid=user_id: self.choose_user(uid)
            ).pack(side="right", padx=5)

    def submit_new_user(self):

        name = self.user_entries["Name"].get().strip()
        age = self.user_entries["Age"].get().strip()
        weight = self.user_entries["Weight"].get().strip()
        allergies = self.user_entries["Allergies"].get().strip()
        conditions = self.user_entries["Conditions"].get().strip()

        if not all([name, age, weight, allergies, conditions]):
            messagebox.showerror(
                "Missing Information",
                "Please complete all fields. Enter N/A if applicable.",
                parent=self
            )

            return

        try:

            age_number = float(age)
            weight_number = float(weight)

            if (
                    not math.isfinite(age_number)
                    or not math.isfinite(weight_number)
                    or age_number < 0
                    or weight_number <= 0
            ):
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Information",
                "Enter a valid nonnegative age and positive weight.",
                parent=self
            )

            return

        user_id = create_user_gui(
            self.data,
            name,
            age,
            weight,
            allergies,
            conditions
        )

        self.current_user = user_id

        messagebox.showinfo(
            "Success",
            f"User {name} created successfully!",
            parent=self
        )

        self.show_manage_users()

    def choose_user(self, user_id):

        self.current_user = user_id

        name = self.data["users"][user_id]["name"]

        messagebox.showinfo(
            "User Selected",
            f"{name} is now the selected user.",
            parent=self
        )

        self.navigate("Dashboard")

    def remove_user(self, user_id):

        name = self.data["users"][user_id]["name"]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete {name}?\n\n"
            "All associated medications will also be deleted.",
            parent=self
        )

        if confirm:

            if delete_user_gui(self.data, user_id):

                if self.current_user == user_id:
                    self.current_user = None

                messagebox.showinfo(
                    "User Deleted",
                    f"{name} has been deleted.",
                    parent=self
                )

                self.show_manage_users()

if __name__ == "__main__":
    app = MedicationTrackerApp()
    app.mainloop()