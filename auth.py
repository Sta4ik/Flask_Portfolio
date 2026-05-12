from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, render_template, url_for, request, redirect, session
from models import User, Portfolio, db
from logs import writeLog

def initAuthMethods(app, SIMPLE_CAPTCHA):
    @app.route('/reg', methods=['POST', 'GET'])
    def reg():        
        generatedCaptcha = SIMPLE_CAPTCHA.create()
        if request.method == "POST":
            login = request.form['login']
            password = request.form['password']
            repeatPassword = request.form['repeatpassword']
            if password != repeatPassword:
                writeLog(login, "Ошибка регистрации. Пароли не совпадают")
                return render_template('reg.html', error="Пароли не совпадают", captcha=generatedCaptcha)
            else:
                c_hash = request.form.get('captcha-hash')
                c_text = request.form.get('captcha-text')
                if not SIMPLE_CAPTCHA.verify(c_text, c_hash):
                    writeLog(login, "Ошибка регистрации. Неверная капча")
                    return render_template('reg.html', error="Неверная капча", captcha=generatedCaptcha)
                else:
                    password = generate_password_hash(password)
                    user = User(login=login, password=password)
                    porfolio = Portfolio(login=login)

            try:
                db.session.add(user)
                db.session.add(porfolio)
                db.session.commit()
                
                session.permanent = True
                session['login'] = login
                writeLog(login, "Успешный регистрация")
                return redirect('/main')
            except:
                writeLog(login, "Ошибка регистрации. Данный пользователь уже существует")
                return render_template('reg.html', error="Данный пользователь уже существует", captcha=generatedCaptcha)
        else:
            if 'login' in session:
                return redirect('/main')
            writeLog('None', "Просмотр reg")
            return render_template('reg.html', captcha=generatedCaptcha)

    @app.route('/', methods=['POST', 'GET'])
    @app.route('/login', methods=['POST', 'GET'])
    def login():
        if request.method == "POST":
            login = request.form['login']
            password = request.form['password']

            user = User.query.filter_by(login=login).first()

            if not user:
                writeLog(login, "Ошибка входа. Пользователя не существует")
                return render_template('login.html', error="Пользователя не существует")

            if not check_password_hash(user.password, password):
                writeLog(login, "Ошибка входа. Неверный пароль")
                return render_template('login.html', error="Неверный пароль")
            else:
                session.permanent = True
                session['login'] = login
                writeLog(login, "Успешный вход")
                return redirect('/main')
        else:
            if 'login' in session:
                return redirect('/main')
            writeLog('None', "Просмотр login")
            return render_template('login.html')
        

    @app.route('/logout')
    def logout():
        if 'login' in session:
            writeLog(session['login'], "Выход пользователя")
        session.pop('login', None)
        return redirect('/login')