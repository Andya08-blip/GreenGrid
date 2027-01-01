
from datetime import datetime
import os

def get_learning_entry():

    print("\n🌱 GreenGrid Learning Journal")
    print("-----------------------------")

    topic = input("What did you learn today? ").strip()
    description = input("What did you learn about it? ").strip()

    if not topic or not description:
        print("⚠️ Both fields are required!")
        return False

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    os.makedirs("daily_log", exist_ok=True)

    with open("daily_log/learning.md", "a", encoding="utf-8") as file:

        file.write(f"\n## {date}\n")
        file.write(f"**Time:** {time}\n\n")
        file.write(f"**Topic:** {topic}\n\n")
        file.write(f"**Learning:** {description}\n\n")
        file.write("---\n")

    print("\n✅ Learning entry saved!")
    return True


while True:

    get_learning_entry()

    choice = input("\nAdd another entry? (yes/no): ").lower()

    if choice != "yes":
        print("\n🌱 Great work! See you tomorrow.")
        break
