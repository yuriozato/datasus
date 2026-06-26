import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "changeme")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    LOG_DIR = os.getenv("LOG_DIR", "logs")
    LOG_FILE = os.getenv("LOG_FILE", "app.log")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    os.makedirs(LOG_DIR, exist_ok=True)

class DevelopmentConfig(Config):
    DEBUG = True