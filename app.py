from flask import Flask, render_template, url_for, request, redirect, session, abort
from flask_sqlalchemy import SQLAlchemy
from datetime import timedelta
import credits as cr
from models import Portfolio, db
from flask_simple_captcha import CAPTCHA
from logs import writeLog

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = f"{cr.accountDB}"
app.config['SQLALCHEMY_BINDS'] = {
    'log': f"{cr.logDB}",
    'portfolio': f"{cr.portfolioDB}"
}
app.secret_key = f"{cr.secret_key}"
app.permanent_session_lifetime = timedelta(minutes=3)
SIMPLE_CAPTCHA = CAPTCHA(config=cr.CONFIG_CAPTCHA)
app = SIMPLE_CAPTCHA.init_app(app)

db.init_app(app)

@app.route('/main')
def mainPage():
    if 'login' not in session:
        abort(403)

    allPortfolio = Portfolio.query.all()
    
    writeLog(session['login'], "Просмотр main")
    return render_template('main.html', allPortfolio=allPortfolio)

@app.route('/portfolio/<login>')
def portfolio(login):
    if 'login' not in session:
        abort(403)
    
    portfolio = Portfolio.query.filter_by(login=login).first()
    
    writeLog(session['login'], f"Просмотр портфолио {login}")
    return render_template('portfolio.html', portfolio=portfolio)

@app.route('/portfolio/<login>/edit', methods=['GET', 'POST'])
def editPortfolio(login):
    if 'login' not in session:
        abort(403)
    
    if session['login'] != login:
        abort(403)
    
    portfolio = Portfolio.query.filter_by(login=login).first()
    
    if request.method == 'POST':
        portfolio.name = request.form['name']
        portfolio.description = request.form['description']
        portfolio.project = request.form['project']
        
        db.session.commit()
        return redirect(f'/portfolio/{login}')
    
    writeLog(session['login'], f"Редактирование портфолио")
    return render_template('editPortfolio.html', portfolio=portfolio)
    
@app.errorhandler(403)
def forbidden(err):
    if 'login' in session:
        writeLog(session['login'], "403")
    else:
        writeLog("None", "403")
    return render_template('403.html')

@app.errorhandler(404)
def notFound(err):
    if 'login' in session:
        writeLog(session['login'], "404")
    else:
        writeLog("None", "404")
    return render_template('404.html')

from auth import initAuthMethods
initAuthMethods(app, SIMPLE_CAPTCHA)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, ssl_context='adhoc')