from os import getenv

from dotenv import load_dotenv

load_dotenv()


class Config:
    API_ID = getenv("API_ID")
    API_HASH = getenv("API_HASH")
    SESSION_STRING = getenv("SESSION_STRING")

    DB_NAME = "data/recipients.db"
