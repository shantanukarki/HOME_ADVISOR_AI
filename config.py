import os
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()

class Config:

    SECRET_KEY = os.getenv("FLASK_SECRET_KEY")

    DATABASE_PATH = "database/homeadvisor.db"

    # Session
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False      # Change to True after HTTPS deployment
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)

    # Flask security
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024   # 2 MB max request size

    # Production
    DEBUG = False
    TESTING = False