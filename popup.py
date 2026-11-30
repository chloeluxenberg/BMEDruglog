import tkinter as tk
from tkinter import messagebox
import sys

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    message = sys.argv[1] if len(sys.argv) > 1 else "Test reminder"

    messagebox.showinfo("Medication Reminder", message)

    root.destroy()
