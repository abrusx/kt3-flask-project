# Каталог фильмов на Flask

## Возможности
- Просмотр списка фильмов (`GET /movies`) и карточки фильма (`GET /movies/<id>`)
- Добавление фильма на отдельной странице (`GET/POST /movies/new`)
- Редактирование фильма (`GET/POST /movies/<id>/edit`)
- Удаление фильма (`POST /movies/<id>/delete`)
- Поиск по названию (`GET /movies?q=...`)
- Хранение данных в списке словарей в памяти

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

После запуска открыть в браузере: http://127.0.0.1:5000/
