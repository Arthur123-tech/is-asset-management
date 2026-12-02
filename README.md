# Информационная система учёта оборудования

Учебный проект по МДК.01.02. Интерфейс написан на PyQt6, слой доступа к данным использует SQLite.

## Запуск в Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/main.py
```

## Фильтрация оборудования

Метод `AssetDAL.filter_by_cost(minimum, maximum)` принимает цены в копейках и возвращает строки `(id, name, cost_kopecks)` в порядке возрастания цены. Обе границы включены. Перед использованием на новой базе вызовите `create_schema()`.
