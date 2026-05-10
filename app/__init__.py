from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

from .config import Config
app.config.from_object(Config)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db = SQLAlchemy(app)

from . import models, views

with app.app_context():
    db.create_all()