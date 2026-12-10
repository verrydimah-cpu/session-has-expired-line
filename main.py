import os

LINE = (
    "For your security, your session has expired and taken your unsaved "
    "work with it. Please log in again — 'Remember me' only remembered "
    "the checkbox."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
