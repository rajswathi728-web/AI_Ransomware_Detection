import time
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ransomware_db"]
collection = db["attack_logs"]
alerts = db["ai_alerts"]

THRESHOLD = 10  # suspicious if more than 10 changes in 10 seconds

print("AI ransomware detection started...")

while True:
    current_time = time.time()
    last_10_seconds = current_time - 10

    events = list(collection.find())

    if len(events) > THRESHOLD:
        alert = {
            "alert": "AI_RANSOMWARE_BEHAVIOR_DETECTED",
            "file_changes": len(events),
            "time": time.ctime()
        }

        alerts.insert_one(alert)

        print("🚨 AI ALERT: Suspicious rapid file activity detected!")

    time.sleep(10)