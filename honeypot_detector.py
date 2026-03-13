from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pymongo import MongoClient
import time

client = MongoClient("mongodb://localhost:27017/")
db = client["ransomware_db"]
collection = db["alerts"]

HONEYPOT_PATH = "C:/Users/rajsw/OneDrive/Desktop/AI_Ransomware_Detection/honeypot"

class HoneypotHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if not event.is_directory:
            alert = {
                "alert_type": "HONEYPOT_FILE_MODIFIED",
                "file": event.src_path,
                "time": time.ctime()
            }

            collection.insert_one(alert)

            print("🚨 ALERT! Honeypot file was modified")
            print("File:", event.src_path)

event_handler = HoneypotHandler()
observer = Observer()
observer.schedule(event_handler, HONEYPOT_PATH, recursive=True)

observer.start()

print("Honeypot monitoring started...")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()