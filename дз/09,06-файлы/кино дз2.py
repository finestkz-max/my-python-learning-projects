import csv

# Список фильмов
movies = [
    {"title": "Дюна", "year": 2021, "genre": "Фантастика"},
    {"title": "Аватар: Путь воды", "year": 2022, "genre": "Фантастика"},
    {"title": "Оппенгеймер", "year": 2023, "genre": "Драма"},
    {"title": "Барби", "year": 2023, "genre": "Комедия"},
    {"title": "Человек-паук: Нет пути домой", "year": 2021, "genre": "Боевик"}
]

# Запись данных в CSV-файл
with open("movies.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["title", "year", "genre"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(movies)

# Чтение данных из файла
print("Фильмы, выпущенные после 2020 года:")

with open("movies.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for movie in reader:
        if int(movie["year"]) > 2020:
            print(
                f"{movie['title']} ({movie['year']}) - {movie['genre']}"
            )