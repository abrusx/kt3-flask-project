from flask import Flask, abort, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "secret-key"

movies = [
    {
        "id": 1,
        "title": "Интерстеллар",
        "genre": "Фантастика",
        "year": 2014,
        "director": "Кристофер Нолан",
    },
    {
        "id": 2,
        "title": "Начало",
        "genre": "Триллер",
        "year": 2010,
        "director": "Кристофер Нолан",
    },
    {
        "id": 3,
        "title": "Матрица",
        "genre": "Киберпанк",
        "year": 1999,
        "director": "Сёстры Вачовски",
    },
    {
        "id": 4,
        "title": "Зелёная миля",
        "genre": "Драма",
        "year": 1999,
        "director": "Фрэнк Дарабонт",
    },
]


def get_next_id() -> int:
    if not movies:
        return 1
    return max(movie["id"] for movie in movies) + 1


def find_movie(movie_id: int) -> dict:
    for movie in movies:
        if movie["id"] == movie_id:
            return movie
    abort(404)


def validate_movie_form(form_data: dict) -> tuple[dict, dict]:
    data = {
        "title": form_data.get("title", "").strip(),
        "genre": form_data.get("genre", "").strip(),
        "year": form_data.get("year", "").strip(),
        "director": form_data.get("director", "").strip(),
    }
    errors = {}

    if not data["title"]:
        errors["title"] = "Введите название фильма"
    if not data["genre"]:
        errors["genre"] = "Введите жанр"
    if not data["director"]:
        errors["director"] = "Введите режиссёра"

    if not data["year"]:
        errors["year"] = "Введите год выхода"
    else:
        try:
            year_int = int(data["year"])
            if year_int < 1895 or year_int > 2100:
                errors["year"] = "Укажите корректный год (от 1895 до 2100)"
            else:
                data["year"] = year_int
        except ValueError:
            errors["year"] = "Год должен быть числом"

    return data, errors


@app.route("/")
def home():
    return redirect(url_for("movies_index"))


@app.route("/movies")
def movies_index():
    query = request.args.get("q", "").strip()
    if query:
        filtered_movies = [
            movie for movie in movies if query.lower() in movie["title"].lower()
        ]
    else:
        filtered_movies = movies
    return render_template("index.html", movies=filtered_movies, query=query)


@app.route("/movies/new", methods=["GET", "POST"])
def new_movie():
    movie_data = {"title": "", "genre": "", "year": "", "director": ""}
    errors = {}

    if request.method == "POST":
        movie_data, errors = validate_movie_form(request.form)
        if not errors:
            new_item = {
                "id": get_next_id(),
                **movie_data,
            }
            movies.append(new_item)
            flash("Фильм успешно добавлен!")
            return redirect(url_for("movies_index"))

    return render_template("new.html", movie=movie_data, errors=errors)


@app.route("/movies/<int:movie_id>")
def show_movie(movie_id: int):
    movie = find_movie(movie_id)
    return render_template("show.html", movie=movie)


@app.route("/movies/<int:movie_id>/edit", methods=["GET", "POST"])
def edit_movie(movie_id: int):
    movie = find_movie(movie_id)
    errors = {}

    if request.method == "POST":
        updated_data, errors = validate_movie_form(request.form)
        if not errors:
            movie.update(updated_data)
            flash("Изменения сохранены!")
            return redirect(url_for("show_movie", movie_id=movie["id"]))
        form_movie = {"id": movie["id"], **updated_data}
        return render_template("edit.html", movie=form_movie, errors=errors)

    return render_template("edit.html", movie=movie, errors=errors)


@app.route("/movies/<int:movie_id>/delete", methods=["POST"])
def delete_movie(movie_id: int):
    movie = find_movie(movie_id)
    movies.remove(movie)
    flash("Фильм удалён!")
    return redirect(url_for("movies_index"))


if __name__ == "__main__":
    app.run(debug=True)
