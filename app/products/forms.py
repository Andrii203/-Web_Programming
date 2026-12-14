from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, DecimalField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange


class ProductForm(FlaskForm):
    name = StringField(
        "Назва товару",
        validators=[
            DataRequired(message="Введіть назву товару."),
            Length(min=3, max=120, message="Назва товару повинна містити щонайменше 3 символи.")
        ]
    )
    content = TextAreaField(
        "Опис товару",
        render_kw={"rows": 5, "cols": 40},
        validators=[
            DataRequired(message="Введіть опис товару."),
            Length(min=5, max=2000, message="Опис повинен містити від 5 до 2000 символів.")
        ]
    )
    price = DecimalField(
        "Ціна (грн)",
        places=2,
        validators=[
            DataRequired(message="Вкажіть ціну товару."),
            NumberRange(min=0.01, message="Ціна повинна бути додатним числом.")
        ]
    )
    category = SelectField(
        "Категорія",
        choices=[
            ("laptops", "Ноутбуки"),
            ("smartphones", "Смартфони"),
            ("desktops", "Настільні ПК"),
            ("accessories", "Аксесуари")
        ],
        validators=[DataRequired(message="Оберіть категорію товару.")]
    )
    quantity = IntegerField(
        "Кількість одиниць",
        validators=[
            NumberRange(min=0, message="Кількість не може бути від'ємною.")
        ],
        default=0
    )
    image = FileField(
        "Зображення товару (PNG, JPG, JPEG)",
        validators=[
            FileAllowed(["png", "jpg", "jpeg"], "Дозволені лише зображення у форматах PNG, JPG, JPEG.")
        ]
    )
    submit = SubmitField("Зберегти товар")
