import os
import shutil

SOURCE = "test_folder"
BACKUP = "backup_folder"

os.makedirs(SOURCE, exist_ok=True)
os.makedirs(BACKUP, exist_ok=True)

def backup_files():
    for file in os.listdir(SOURCE):
        src = os.path.join(SOURCE, file)
        dst = os.path.join(BACKUP, file)

        if os.path.isfile(src):
            shutil.copy2(src, dst)

    print("Backup completed")