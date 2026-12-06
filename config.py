
import os
from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:

    SECRET_KEY = os.getenv("FLASK_SECRET_KEY")

    if not SECRET_KEY:
        raise RuntimeError(
            "FLASK_SECRET_KEY is missing. Add it to your .env file."
        )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(
            BASE_DIR,
            "instance",
            "news_credibility.db"
        )
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
