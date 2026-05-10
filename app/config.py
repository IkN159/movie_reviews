import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI", "sqlite:///films.db")
    SECRET_KEY = os.getenv("SECRET_KEY", "qwerty1234567890zxcvbnm1234567890")
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "images")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024