import urllib.request
import json
import time

print("Клиент запущен. Отправляю запросы к web-app")

time.sleep(5)

while True:
    try:
        with urllib.request.urlopen('http://web-app:8000/') as response:
            data = json.loads(response.read().decode('utf-8'))
            print(f"Сервер ответил: {data['message']} | Время: {data['time']}")
    except Exception as e:
        print(f"Error: {e}")
    

    time.sleep(10)