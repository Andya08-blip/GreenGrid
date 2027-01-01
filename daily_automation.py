
from datetime import date
import os

# Daily programming knowledge bank
lessons = [
    ("Python Variables", "Variables store data using names. Example: name = 'GreenGrid'."),
    ("Python Functions", "Functions are reusable blocks of code defined using def."),
    ("Python Lists", "Lists store multiple values in an ordered, changeable collection."),
    ("Python Dictionaries", "Dictionaries store data as key-value pairs."),
    ("Python Loops", "For and while loops allow repetitive execution of code."),
    ("Python File Handling", "The open() function allows Python to read and write files."),
    ("Python Modules", "Modules allow us to reuse code from other Python files.")
]

today = date.today()
index = today.toordinal() % len(lessons)

topic, description = lessons[index]

os.makedirs("daily_log", exist_ok=True)

filename = f"daily_log/{today}.md"

if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"# Daily Learning - {today}\n\n")
        file.write(f"## {topic}\n\n")
        file.write(f"{description}\n")

    print(f"Created today's learning card: {topic}")

else:
    print("Today's learning card already exists.")
