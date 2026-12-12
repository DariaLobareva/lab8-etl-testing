import pytest
import pandas as pd
import sqlite3
from etl_pipeline import ETLPipeline


class TestETLPipeline:

    def setup_method(self):
        """Подготовка перед каждым тестом"""
        self.pipeline = ETLPipeline()
        self.test_file = 'data/raw_data.csv'

    def test_extract(self):
        """Тестируем извлечение данных"""
        # Запускаем извлечение
        data = self.pipeline.extract(self.test_file)
        # Проверяем что данные не пустые
        assert data is not None
        assert len(data) > 0
        # Проверяем структуру данных
        expected_columns = ['id', 'name', 'age', 'salary', 'department', 'join_date']
        assert list(data.columns) == expected_columns

    def test_transform(self):
        """Тестируем преобразование данных"""
        # Извлекаем и преобразуем данные
        self.pipeline.extract(self.test_file)
        transformed_data = self.pipeline.transform()
        # Проверяем новые колонки
        assert 'experience_years' in transformed_data.columns
        assert 'salary_category' in transformed_data.columns
        # Проверяем что имена очищены
        names = transformed_data['name'].tolist()
        for name in names:
            assert name == name.strip()  # Нет лишних пробелов
        # Проверяем категории зарплат
        salary_categories = transformed_data['salary_category'].unique()
        expected_categories = ['Низкая', 'Средняя', 'Высокая']
        for category in salary_categories:
            assert category in expected_categories

    def test_load(self):
        """Тестируем загрузку в базу"""
        # Запускаем полный ETL
        self.pipeline.run_pipeline(self.test_file)
        # Проверяем что база создана и данные есть
        conn = sqlite3.connect('employees.db')
        # Читаем данные из базы
        db_data = pd.read_sql('SELECT * FROM employees', conn)
        conn.close()
        # Проверяем что данные загружены
        assert len(db_data) > 0
        assert 'experience_years' in db_data.columns

    def test_data_quality(self):
        """Тестируем качество данных"""
        self.pipeline.extract(self.test_file)
        data = self.pipeline.transform()
        # Проверяем что нет пустых значений в важных полях
        assert data['id'].notna().all()
        assert data['name'].notna().all()
        assert data['salary'].notna().all()
        # Проверяем что зарплаты положительные
        assert (data['salary'] > 0).all()
        # Проверяем что возраст в разумных пределах
        assert (data['age'] >= 18).all()
        assert (data['age'] <= 70).all()
# Запуск тестов


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
