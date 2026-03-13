import psutil
import time

print("Automatic ransomware response system started...")

suspicious_names = ["cmd", "encrypt", "ransom", "malware"]

detected = set()

while True:
    for process in psutil.process_iter(['pid', 'name']):
        try:
            name = process.info['name'].lower()

            for keyword in suspicious_names:
                if keyword in name and name not in detected:
                    print("🚨 Suspicious process detected:", name)
                    detected.add(name)

        except:
            pass

    time.sleep(5)