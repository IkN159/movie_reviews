import os
from flask import render_template, redirect, url_for, current_app
from werkzeug.utils import secure_filename

from . import app, db
from .models import Movie, Review
from .forms import ReviewForm, MovieForm

@app.route("/")
def index():
    movies = Movie.query.order_by(Movie.id.desc()).all()
    return render_template("index.html", movies=movies)

@app.route("/movie/<int:id>", methods=["GET", "POST"])
def movie(id):
    movie = Movie.query.get_or_404(id)
    avg_score = 0
    if movie.reviews:
        avg_score = round(sum(r.score for r in movie.reviews) / len(movie.reviews), 2)

    form = ReviewForm()
    if form.validate_on_submit():
        review = Review(
            name=form.name.data,
            text=form.text.data,
            score=int(form.score.data),
            movie_id=movie.id
        )
        db.session.add(review)
        db.session.commit()
        return redirect(url_for("movie", id=movie.id))
    return render_template("movie.html", movie=movie, avg_score=avg_score, form=form)

@app.route('/add_movie', methods=['GET', 'POST'])
def add_movie():
    form = MovieForm()
    if form.validate_on_submit():
        file = form.image.data
        filename = secure_filename(file.filename)
        upload_folder = current_app.config['UPLOAD_FOLDER']
        
        print(f'Папка загрузки: {upload_folder}')
        os.makedirs(upload_folder, exist_ok=True)
        
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        print(f'Файл сохранён: {file_path}')
        print(f'Файл существует: {os.path.exists(file_path)}')
        
        movie = Movie(
            title=form.title.data,
            description=form.description.data,
            image=filename
        )
        db.session.add(movie)
        db.session.commit()
        return redirect(url_for('index'))
    else:
        if form.errors:
            print('Ошибки формы:', form.errors)
    return render_template('add_movie.html', form=form)

@app.route("/reviews")
def reviews():
    reviews = Review.query.order_by(Review.created_date.desc()).all()
    return render_template("reviews.html", reviews=reviews)

@app.route("/delete_review/<int:id>")
def delete_review(id):
    review = Review.query.get_or_404(id)
    db.session.delete(review)
    db.session.commit()
    return redirect(url_for("reviews"))