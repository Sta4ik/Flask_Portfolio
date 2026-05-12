from models import Log, db
from datetime import datetime

def writeLog(login, action):
    try:
        log = Log(login=login, action=action, date=datetime.now().date(), time=datetime.now())
        db.session.add(log)
        db.session.commit()
    except Exception as e:
        print(f"Ошибка лога: {e}")
        db.session.rollback()