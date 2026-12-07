import json
import os
import urllib.parse
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL = os.environ["TELEGRAM_CHANNEL"]

with open("posts.json", "r", encoding="utf-8") as file:
    posts = json.load(file)

if not posts:
    raise ValueError("В posts.json нет публикаций")

from datetime import datetime, timezone

today = datetime.now(timezone.utc).date()
post = posts[today.toordinal() % len(posts)]

if "Здесь будет" in post["quote"]:
    raise ValueError("Сначала добавьте настоящую цитату в posts.json")

message = (
    f'«{post["quote"]}»\n\n'
    f'— {post["author"]}\n\n'
    f'{post["comment"]}'
)

data = urllib.parse.urlencode({
    "chat_id": CHANNEL,
    "text": message
}).encode("utf-8")

request = urllib.request.Request(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    data=data
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

if not result.get("ok"):
    raise RuntimeError(f"Ошибка Telegram: {result}")

print("Публикация успешно отправлена!")
