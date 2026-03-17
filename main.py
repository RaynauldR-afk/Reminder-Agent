import schedule
import time
from datetime import datetime
from agent import parse_reminder
from reminder_store import add_reminder, get_reminders

def check_reminders():
    now=datetime.now().strftime("%Y-%m-%d %H:%M")

    for r in get_reminders():
        if r["time"]==now:
            print(f"Reminder: {r['task']}")


def run():
    while True:
        user_input= input ("Enter reminder: ")

        task, time_str=parse_reminder(user_input)

        if task:
            add_reminder(task, time_str)
            print(f"Reminder set: {task} at {time_str}")

        else:
            print("Could not understand reminder")

        schedule.run_pending()
        time.sleep(1)

schedule.every(1).minutes.do(check_reminders)

if __name__=="__main__":
    run()


        