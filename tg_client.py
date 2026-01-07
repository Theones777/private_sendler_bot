import asyncio

from telethon import events, TelegramClient
from telethon.errors import FloodWaitError
from telethon.sessions import StringSession

from config import Config
from db import cur, conn

client = TelegramClient(
    StringSession(Config.SESSION_STRING),
    Config.API_ID,
    Config.API_HASH
)

draft_text = None


def get_recipients():
    cur.execute("SELECT username FROM recipients")
    return [r[0] for r in cur.fetchall()]


@client.on(events.NewMessage(outgoing=True))
async def handler(event):
    global draft_text
    text = event.text.strip()

    if text.startswith("/add "):
        username = text.split(maxsplit=1)[1]
        cur.execute("INSERT OR IGNORE INTO recipients VALUES (?)", (username,))
        conn.commit()
        await event.reply(f"Добавлен: {username}")

    elif text.startswith("/remove "):
        username = text.split(maxsplit=1)[1]
        cur.execute("DELETE FROM recipients WHERE username=?", (username,))
        conn.commit()
        await event.reply(f"Удалён: {username}")

    elif text == "/list":
        users = get_recipients()
        msg = "\n".join(users) if users else "Список пуст"
        await event.reply(msg)

    elif text == "/broadcast":
        draft_text = None
        await event.reply("Отправьте текст рассылки следующим сообщением")

    elif draft_text is None and text not in {
        "/confirm",
        "/cancel",
    } and not text.startswith("/"):
        draft_text = text
        count = len(get_recipients())
        await event.reply(
            f"Текст рассылки:\n\n{draft_text}\n\n"
            f"Получателей: {count}\n\n"
            f"/confirm — отправить\n"
            f"/cancel — отменить"
        )

    elif text == "/cancel":
        draft_text = None
        await event.reply("Рассылка отменена")

    elif text == "/confirm" and draft_text:
        users = get_recipients()
        await event.reply(f"Начинаю отправку ({len(users)} сообщений)")

        for username in users:
            try:
                await client.send_message(username, draft_text)
                await asyncio.sleep(3)
            except FloodWaitError as e:
                await asyncio.sleep(e.seconds)
            except Exception as e:
                await event.reply(f"Ошибка для {username}: {e}")

        draft_text = None
        await event.reply("Рассылка завершена")
