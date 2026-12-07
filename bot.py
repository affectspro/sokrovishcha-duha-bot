import json
import os
import requests
from datetime import datetime, timezone

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL = os.environ["TELEGRAM_CHANNEL"]

with open("posts.json", "r", encoding="utf-8") as file:
    posts = json.load(file)

if not posts:
    raise ValueError("Нет публикаций в posts.json")

today = datetime.now(timezone.utc).date()
post = posts[today.toordinal() % len(posts)]

if "Здесь будет" in post["quote"]:
    raise ValueError("В posts.json осталась тестовая запись")

text = (
    f'«{post["quote"]}»\n\n'
    f'— {post["author"]}\n\n'
    f'{post["comment"]}'
)

if len(text) > 1024:
    raise ValueError("Текст превышает лимит подписи Telegram к фотографии — 1024 символа")

image_path = post["image"]

if not os.path.isfile(image_path):
    raise FileNotFoundError(f"Не найдено изображение: {image_path}")

url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"

with open(image_path, "rb") as image:
    response = requests.post(
        url,
        data={"chat_id": CHANNEL, "caption": text},
        files={"photo": image}
    )

result = response.json()

if not result.get("ok"):
    raise RuntimeError(f"Ошибка Telegram: {result}")

print("Публикация с изображением успешно отправлена!")
