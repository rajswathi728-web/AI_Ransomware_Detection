import os
import shutil

SOURCE = "test_folder"
BACKUP = "backup_folder"

def recover_files():
    for file in os.listdir(BACKUP):
        src = os.path.join(BACKUP, file)
        dst = os.path.join(SOURCE, file)

        if os.path.isfile(src):
            shutil.copy2(src, dst)

    print("Files recovered from backup")