import os
import random
import time
import requests

API_TOKEN = os.environ["API_TOKEN"]
GROUP_CHAT_ID = os.environ["GROUP_CHAT_ID"]

# Проверяем, запустили ли мы бота вручную для теста
is_manual_test = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"

if is_manual_test:
    print("Ручной тестовый запуск! Отправляем гифку через 3 секунды...")
    time.sleep(3)
else:
    # С 07:40 до 13:00 ровно 320 минут (19 200 секунд)
    delay_seconds = random.randint(0, 19200)
    minutes = delay_seconds // 60
    print(f"Пятница! Ждём случайную задержку: {minutes} мин. ({delay_seconds} сек.)...")
    time.sleep(delay_seconds)

base_url = "https://" + "api.telegram.org" + "/bot"
url = base_url + API_TOKEN + "/sendAnimation"

with open("1.mp4", "rb") as video_file:
    response = requests.post(
        url,
        data={"chat_id": GROUP_CHAT_ID},
        files={"animation": video_file}
    )

print("Ответ Telegram:", response.status_code, response.text)
