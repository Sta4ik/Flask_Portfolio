# credits.py — заполнение конфигурации

В файле `credits.py` необходимо указать свои ключи и пути к базам данных.

## Пример заполнения

```python
CONFIG_CAPTCHA = {
    'SECRET_CAPTCHA_KEY': 'СЕКРЕТНЫЙ КЛЮЧ ДЛЯ КАПЧИ',
    'CAPTCHA_LENGTH': 6,
    'CAPTCHA_DIGITS': False,
    'EXPIRE_SECONDS': 600,
}

accountDB = "СТРОКА ПОДКЛЮЧЕНИЯ К БД С ЮЗЕРАМИ"
logDB = "СТРОКА ПОДКЛЮЧЕНИЯ К БД С ЛОГАМИ"
portfolioDB = "СТРОКА ПОДКЛЮЧЕНИЯ К БД С ПОРТФОЛИО"

secret_key = "СЕКРЕТНЫЙ КЛЮЧ ДЛЯ ФЛАСК"
```