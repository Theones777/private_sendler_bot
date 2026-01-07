import asyncio

from tg_client import client


async def main():
    await client.start()
    print("Userbot запущен")
    await client.run_until_disconnected()


asyncio.run(main())
