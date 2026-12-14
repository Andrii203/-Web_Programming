from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email, Regexp


class ContactForm(FlaskForm):
    name = StringField(
        "Name",
        validators=[
            DataRequired(message="Ім'я є обов'язковим полем."),
            Length(min=4, max=10, message="Довжина імені повинна бути від 4 до 10 символів.")
        ]
    )
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email є обов'язковим полем."),
            Email(message="Введіть коректну електронну адресу.")
        ]
    )
    phone = StringField(
        "Phone",
        validators=[
            DataRequired(message="Номер телефону є обов'язковим."),
            Regexp(
                r"^\+380\d{9}$",
                message="Телефон повинен відповідати формату +380XXXXXXXXX."
            )
        ]
    )
    subject = SelectField(
        "Subject",
        choices=[
            ("general", "Загальне запитання"),
            ("development", "Розробка вебзастосунку / CRM"),
            ("cooperation", "Співпраця та партнерство"),
            ("support", "Технічна підтримка")
        ],
        validators=[DataRequired(message="Оберіть тему звернення.")]
    )
    message = TextAreaField(
        "Message",
        validators=[
            DataRequired(message="Повідомлення є обов'язковим."),
            Length(max=500, message="Повідомлення не може перевищувати 500 символів.")
        ]
    )
    submit = SubmitField("Send Message")
