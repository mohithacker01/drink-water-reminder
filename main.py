import time
from notifypy import Notify

notification = Notify()
notification.title = "💧 Water Reminder"
notification.message = "Time to drink water! Stay hydrated ✅"

while True:
    notification.send()
    time.sleep(5)  # 1 hour
