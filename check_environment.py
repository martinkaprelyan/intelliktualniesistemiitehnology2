"""Проверка окружения Anaconda для ноутбуков курса.

Запуск:
    python check_environment.py
"""
from __future__ import annotations

import importlib
import platform
import sys

REQUIRED = {
    "numpy": "1.26",
    "pandas": "2.2",
    "matplotlib": "3.9",
    "seaborn": "0.13",
    "sklearn": "1.5",
    "jupyter_core": None,
    "ipykernel": None,
    "sqlite3": None,
}


def main() -> int:
    print("Python:", sys.version.split()[0])
    print("Реализация:", platform.python_implementation())
    print("ОС:", platform.platform())
    print("Интерпретатор:", sys.executable)
    print("-" * 60)

    failed = False
    for name, expected in REQUIRED.items():
        try:
            module = importlib.import_module(name)
            version = getattr(module, "__version__", "встроенный модуль")
            print(f" OK  {name:<12} {version}")
        except Exception as error:  # noqa: BLE001
            failed = True
            print(f"FAIL  {name:<12} {error!r}")

    print("-" * 60)
    if failed:
        print("Не все зависимости установлены.")
        print("Создайте окружение: conda env create -f environment.yml")
        return 1

    print("Окружение готово к запуску ноутбуков.")
    print("Запуск: jupyter notebook")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
