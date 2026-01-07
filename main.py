import asyncio

from tg_client import client


async def main():
    await client.start()
    print("Userbot запущен")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
