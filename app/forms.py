from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired

class ReviewForm(FlaskForm):
    name = StringField("Введи ваше имя", validators=[DataRequired(message="Поле не должно быть пустым")])
    text = TextAreaField("Введите текст отзыва", validators=[DataRequired(message="Поле не должно быть пустым")])
    score = SelectField("Постачьте оценку фильму", choices=[(str(i), str(i)) for i in range(1, 11)], validators=[DataRequired()])
    submit = SubmitField("Добавить отзыв для фильма")

class MovieForm(FlaskForm):
    title = StringField("Название фильма", validators=[DataRequired(message="Поле не должно быть пустым")])
    description = TextAreaField("Описание фильма", validators=[DataRequired(message="Поле не должно быть пустым")])
    image = FileField("Добавление изображения для фильма", validators=[
        FileRequired(message="Поле не должно быть пустым"),
        FileAllowed(["jpg", "jpeg", "png"], message="Неверный формат файла")
    ])
    submit = SubmitField("Добавить фильм")