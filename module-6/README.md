# Модуль 6. Практический проект Titanic: numpy, pandas, seaborn

Ветка: **`module-6`**

## Что внутри

- [`module_6.ipynb`](module_6.ipynb) — ноутбук с выполненными заданиями 6.2–6.7.
- [`titanic.csv`](titanic.csv) — датасет Titanic (891 пассажир).
- [`assets/survived_by_class_sex.png`](assets/survived_by_class_sex.png) —
  график выживаемости по классу и полу.
- [`assets/survivors_by_age_range.png`](assets/survivors_by_age_range.png) —
  график выживших по возрастным диапазонам.

## Задания

| Тема | Что сделано |
|------|-------------|
| 6.2. numpy | `np.arange(1, 11)`, максимум массива |
| 6.3. Статистики numpy | Загрузка Titanic, `pd.DataFrame`, максимальный возраст |
| 6.4. pandas | Фильтрация пассажирок `df[df["Sex"] == "female"]` |
| 6.5. groupby | Доля выживших по порту назначения |
| 6.6. seaborn | `countplot` выживших по классу и полу |
| 6.7. Графики | `pd.qcut` по возрасту и `barplot` выживших |

## Запуск

```bash
jupyter notebook module_6.ipynb
```

[← На главную](../../../tree/main)
