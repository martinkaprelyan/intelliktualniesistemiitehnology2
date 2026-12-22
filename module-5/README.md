# Модуль 5. Базы данных и текстовые форматы данных

Ветка: **`module-5`**

## Что внутри

- [`module_5.ipynb`](module_5.ipynb) — ноутбук с выполненными заданиями 5.1, 5.3–5.7.
- [`titanic.csv`](titanic.csv) — датасет для задания 5.5.
- [`data/example.txt`](data/example.txt) — текстовый файл для задания 5.4.
- `data/students.json` — JSON, создаётся ноутбуком (задание 5.6).
- `data/my_database.db` — база SQLite, создаётся ноутбуком (задание 5.7).

## Задания

| Тема | Что сделано |
|------|-------------|
| 5.1. Терминал | `pwd`, `cd`, смена рабочей директории на `Desktop` и возврат |
| 5.3. pip | `pip list`, версии numpy/pandas/seaborn, команда обновления |
| 5.4. Текстовые данные | Чтение TXT-файла построчно циклом `for` |
| 5.5. CSV | Чтение `titanic.csv` модулем `csv` построчно |
| 5.6. JSON | Создание объекта `to_json` и файла `students.json` |
| 5.7. Хранилища данных | Подключение к SQLite, таблица `students`, выборка |

> В задании 5.7 исправлены опечатки методички: `sqlite3.connection` →
> `sqlite3.connect`, путь `\my_database` → `data/my_database.db`.

## Запуск

```bash
jupyter notebook module_5.ipynb
```

[← На главную](../../../tree/main)
