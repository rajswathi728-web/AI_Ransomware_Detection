from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pymongo import MongoClient
import time

client = MongoClient("mongodb://localhost:27017/")
db = client["ransomware_db"]
collection = db["attack_logs"]

class MonitorHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if not event.is_directory:
            log = {
                "event": "file_modified",
                "file_path": event.src_path,
                "time": time.ctime()
            }

            collection.insert_one(log)

            print("File modified:", event.src_path)

path = "C:\Users\rajsw\OneDrive\Desktop\AI_Ransomware_Detection"

event_handler = MonitorHandler()
observer = Observer()
observer.schedule(event_handler, path, recursive=True)

observer.start()

print("Monitoring started...")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()