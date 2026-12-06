from datetime import datetime
import threading
import time
import subprocess
import sys
from pathlib import Path
import medications


def show_reminders(data, user_id):

    for med in data['users'][user_id]['medications']:
        if med['active']:
            print(f'{med["name"]}: {", ".join(med["times"]) or "No times set"}')

def medication_popup(user_name, med_name, dose, scheduled_time):
    message = (
        f"Time to take your medication!\n\n"
        f"User: {user_name}\n"
        f"Medication: {med_name}\n"
        f"Dose: {dose}\n"
        f"Scheduled time: {scheduled_time}"
    )

    popup_path = Path(__file__).resolve().with_name("popup.py")
    pythonw_path = Path(sys.executable).with_name("pythonw.exe")

    try:
        subprocess.Popen(
            [str(pythonw_path), str(popup_path), message]
        )

    except Exception as e:
        print(f"Popup error: {e}")

def monitor_reminders(data):

    sent_reminders= set()
    last_date= None

    while True:
        now=datetime.now()
        current_time=now.strftime("%H:%M")
        current_date=now.date()


        if current_date!= last_date:
            sent_reminders.clear()
            last_date=current_date

        for user_id, user in data['users'].copy().items():
            for med in user["medications"][:]:
                if not med["active"]:
                    continue
                for scheduled_time in med['times']:
                    formatted_time=datetime.strptime(scheduled_time, '%H:%M').strftime("%H:%M")

                    reminder_key=(
                        user_id,
                        med["id"],
                        formatted_time,
                        current_date

                    )
                    if(
                        current_time== formatted_time
                        and reminder_key not in sent_reminders

                    ):

                        medication_popup(
                            user["name"],
                            med["name"],
                            med["dose"],
                             formatted_time
                        )
                        sent_reminders.add(reminder_key)
        time.sleep(1)

def start_reminders(data):
    reminder_thread= threading.Thread(target=monitor_reminders, args=(data,),daemon=True)
    reminder_thread.start()



