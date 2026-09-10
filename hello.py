import datetime

name = input("Как тебя зовут? ")
current_time = datetime.datetime.now().strftime("%H:%M")

print(f"\nПривет, {name}!")
print(f"Сейчас на часах {current_time}. Твой Linux в WSL и GitHub работают отлично! 🚀")
