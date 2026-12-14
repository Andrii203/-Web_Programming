import logging
from flask import request, redirect, url_for, render_template, flash
from app import app
from app.forms import ContactForm

contact_logger = logging.getLogger("contact_form_logger")
contact_logger.setLevel(logging.INFO)
if not contact_logger.handlers:
    file_handler = logging.FileHandler(app.config["LOG_FILE"], encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    file_handler.setFormatter(formatter)
    contact_logger.addHandler(file_handler)


@app.route("/hello")
def hello_world():
    return "Hello, world!"


@app.route("/")
@app.route("/resume")
def resume():
    profile = {
        "full_name": "Андрій Волосянко",
        "role": "Full-Stack & Backend Developer",
        "location": "Україна",
        "about": (
            "Студент спеціальності «Інженерія програмного забезпечення» (група ІПЗ-31). "
            "Спеціалізуюся на розробці вебзастосунків на Flask та Node.js, REST API, "
            "CRM-системах, Telegram-ботах та проєктуванні баз даних."
        ),
        "education": [
            {
                "institution": "Національний університет",
                "degree": "Бакалавр з інженерії програмного забезпечення (ІПЗ-31)",
                "period": "2023 — 2027",
                "details": "Алгоритми та структури даних, реляційні та NoSQL БД, вебтехнології, тестування ПЗ."
            }
        ],
        "skills": [
            "Проєктування модульної архітектури вебдодатків (Flask Blueprints)",
            "Валідація форм та захист від CSRF (Flask-WTF)",
            "Робота з сесіями, cookies та керування станом користувача",
            "Робота з реляційними БД (Oracle SQL, PostgreSQL) та документоорієнтованими (TinyDB)",
            "Модульне тестування (unittest) та контроль версій Git"
        ],
        "technologies": {
            "Backend": ["Python", "Flask", "Flask-WTF", "Gunicorn", "Node.js", "PHP", "Ruby"],
            "Databases": ["TinyDB", "Oracle SQL", "PL/SQL", "PostgreSQL", "Prisma ORM"],
            "Frontend": ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "Jinja2"],
            "Tools": ["Git", "GitHub", "Render", "Linux", "unittest"]
        },
        "projects": [
            {
                "title": "YAVOREQ CRM для Telegram-дропшипінгу",
                "period": "2026",
                "stack": "Python, Node.js, PostgreSQL, Telegram Bot API",
                "description": "Кастомна CRM-система для автоматизації замовлень, валідації ТТН та обліку виплат."
            },
            {
                "title": "ArchiViz — платформа архітектурної візуалізації",
                "period": "2026",
                "stack": "HTML5, CSS3, JavaScript",
                "description": "Багатосторінковий вебсайт із модульною структурою активів."
            },
            {
                "title": "AI-консультант з підбору відеоігор",
                "period": "2026",
                "stack": "Python, JSON",
                "description": "Система рекомендацій на основі правил із перевіркою сумісності ПК."
            }
        ]
    }
    return render_template("resume.html", title="Резюме — Андрій Волосянко", profile=profile)


@app.route("/homepage")
def home():
    agent = request.user_agent
    return render_template("homepage.html", title="Homepage — Інформація про клієнта", agent=agent)


@app.route("/contact", methods=["GET", "POST"])
@app.route("/contacts", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if request.method == "POST":
        if form.validate_on_submit():
            subject_label = dict(form.subject.choices).get(form.subject.data, form.subject.data)
            contact_logger.info(
                "Name=%s | Email=%s | Phone=%s | Subject=%s | Message=%s",
                form.name.data,
                form.email.data,
                form.phone.data,
                subject_label,
                form.message.data
            )
            flash(
                f"Дякуємо, {form.name.data}! Повідомлення успішно відправлено та записано у лог-файл.",
                "success"
            )
            return redirect(url_for("contact"))
        else:
            flash("Помилка валідації форми. Перевірте коректність заповнення всіх полів.", "danger")

    contact_info = {
        "email": "andrii.volosianko@example.com",
        "telegram": "@YAVOREQ",
        "github": "github.com/volosianko",
        "location": "Івано-Франківська обл., Україна"
    }
    return render_template(
        "contacts.html",
        title="Контакти — Андрій Волосянко",
        form=form,
        contact_info=contact_info
    )
