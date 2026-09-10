import datetime
import requests

name = input("Как тебя зовут? ")
city = input("Введи свой город (на латинице, например, Moscow, Novosibirsk или London): ")

current_time = datetime.datetime.now().strftime("%H:%M")

print(f"\nПривет, {name}!")
print(f"Сейчас на часах {current_time}.")

print("\nЗапрашиваю погоду из интернета... 🌐")

try:
    # Делаем запрос к сервису погоды. Параметр ?format=3 вернет погоду в одну красивую строку со значками
    response = requests.get(f"https://wttr.in{city}?format=3")
    
    if response.status_code == 200:
        print(f"Погода за окном: {response.text.strip()}")
    else:
        print("Не удалось получить погоду. Сервер занят. 😢")
except Exception as e:
    print("Ошибка подключения к интернету. Проверьте сеть. 🔌")

print("\nТвой Linux в WSL и GitHub работают отлично! 🚀")
