from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Log(db.Model):
    __bind_key__ = 'log'
    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(20))
    action = db.Column(db.Text)
    date = db.Column(db.Date, default=datetime.now().date)
    time = db.Column(db.DateTime, default=datetime.now)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(20), unique=True)
    password = db.Column(db.String(200), nullable=False)

class Portfolio(db.Model):
    __bind_key__ = 'portfolio'
    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(20), unique=True)
    name = db.Column(db.Text)
    description = db.Column(db.Text)
    project = db.Column(db.Text)