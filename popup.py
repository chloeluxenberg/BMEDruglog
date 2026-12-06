import tkinter as tk
import sys

if __name__ == "__main__":
    message = sys.argv[1] if len(sys.argv) > 1 else "Test reminder"

    root = tk.Tk()
    root.title("Medication Reminder")
    root.geometry("400x300")
    root.attributes("-topmost", True)
    root.resizable(False, False)

    # Center the window on the screen
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x = (screen_width - 400) // 2
    y = (screen_height - 300) // 2

    root.geometry(f"400x300+{x}+{y}")

    tk.Label(
        root,
        text="Medication Reminder",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    tk.Label(
        root,
        text=message,
        font=("Arial", 12),
        wraplength=350,
        justify="center"
    ).pack(pady=10)

    tk.Button(
        root,
        text="OK",
        command=root.destroy,
        width=15
    ).pack(pady=15)

    root.deiconify()
    root.lift()
    root.focus_force()



    root.mainloop()