reminders=[]

def add_reminder(task,time):
    reminders.append({"task": task, "time":time})

def get_reminders():
    return reminders