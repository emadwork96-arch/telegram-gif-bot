import time
import requests
from datetime import datetime, date, timedelta
import os

TOKEN = os.environ.get("BOT_TOKEN")

CHAT_IDS = [
    -5010741546,
    -1003367832968,
    -1003699920235
]

GIF_PATH = "ciro.gif"

SCHEDULE = {
    "Monday":  ["11:00","12:00","13:00","14:00","14:18","16:00","17:00","18:00"],
    "Tuesday": ["11:00","12:00","13:00","14:00","14:18","16:00","17:00","18:00"],
    "Wednesday":["11:00","12:00","13:00","14:00","14:18","16:00","17:00","18:00"],
    "Thursday":["11:00","12:00","13:00","14:00","14:18","16:00","17:00","18:00"],
    "Friday":  ["11:00","12:00","13:00","15:00","16:00","17:00","18:00"],
    "Saturday":["11:00","12:00","13:00","14:00","16:00","17:00"],
    "Sunday":  ["13:00","14:00","16:00","17:00","18:00"]
}

def send_gif():
    url = f"https://api.telegram.org/bot{TOKEN}/sendAnimation"
    for chat_id in CHAT_IDS:
        with open(GIF_PATH, "rb") as gif:
            requests.post(url, data={"chat_id": chat_id}, files={"animation": gif})

def main():
    print("🚀 Bot started on Render")
    today = date.today()
    sent_today = set()

    while True:
        now = datetime.utcnow() + timedelta(hours=3)  # توقيت تركيا
        weekday = now.strftime("%A")
        current_time = now.strftime("%H:%M")

        if now.date() != today:
            today = now.date()
            sent_today.clear()

        if weekday in SCHEDULE and current_time in SCHEDULE[weekday]:
            if current_time not in sent_today:
                send_gif()
                sent_today.add(current_time)
                time.sleep(60)

        time.sleep(5)

if __name__ == "__main__":
    main()
