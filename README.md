# Flask Лабораторні роботи №1–5

Єдиний проєкт, що об'єднує всі п'ять лабораторних робіт:
- **Лабораторна робота №1:** Віртуальне середовище, `python-dotenv` (`.flaskenv`), `requirements.txt`, `gunicorn`, `Procfile` та підготовка до деплою на `Render.com` (маршрут `/hello` та головний застосунок).
- **Лабораторна робота №2:** Маршрутизація, шаблони Jinja2 (`base.html`, `include`, `url_for`), семантичне резюме з Bootstrap 5 та власними стилями.
- **Лабораторна робота №3:** Модульна архітектура з Blueprints (`users`, `products`), `config.py`, `run.py`, `/homepage` та модульні тести `unittest`.
- **Лабораторна робота №4:** Аутентифікація через сесії (`/users/login`, `/users/profile`, `/users/logout`), flash-повідомлення з категоріями, CRUD для cookies та перемикання світлої/темної теми профілю.
- **Лабораторна робота №5:** Контактна форма на `Flask-WTF` (`forms.py`, CSRF, валідація `+380XXXXXXXXX`, макрос `render_field`, PRG-патерн, запис у лог-файл) та повний CRUD каталогу товарів із `TinyDB` (`data/products.json`) і завантаженням зображень через `FileField`.

## Розгортання на Render.com

1. Завантажте репозиторій на GitHub.
2. На `Render.com` створіть **New -> Web Service** та підключіть репозиторій.
3. Вкажіть:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn run:app`
4. Натисніть **Deploy Web Service**.

## Запуск локально та тести

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m unittest discover tests -v
python run.py
```
