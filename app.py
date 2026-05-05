from flask import Flask, render_template, url_for, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from datetime import timedelta
import credits as cr
from models import User, Log, Porfolio, db

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = f"{cr.accountDB}"
app.config['SQLALCHEMY_BINDS'] = {
    'log': f"{cr.logDB}",
    'portfolio': f"{cr.portfolioDB}"
}
app.secret_key = f"{cr.secret_key}"
app.permanent_session_lifetime = timedelta(minutes=3)

db.init_app(app)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, ssl_context='adhoc')
    db.create_all()