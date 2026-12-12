# Лабораторная работа №8 — тестирование ETL пайплайна

## Как запустить
```
pip install -r requirements.txt
python etl_pipeline.py      # создаст employees.db
python run_all_tests.py     # все тесты
```

## Какие тесты написаны
- `tests/test_etl.py` — extract, transform, load и базовое качество данных
- `test_data_quality.py` — проверки Great Expectations
- `test_performance.py` — время выполнения и память

## Проблемы и решения
- Старые версии pandas и great-expectations не ставятся на Python 3.12 — поднял версии.
- Тесты не видели `etl_pipeline.py` — запускаю pytest из корня проекта (`python -m pytest`).
