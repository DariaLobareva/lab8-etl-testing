import subprocess
import sys


def run_all_tests():
    """Запускаем все тесты автоматически"""
    print("🚀 Запускаем все тесты ETL пайплайна...")
    # Список тестов для запуска
    test_files = [
        "tests/test_etl.py",
        "test_data_quality.py",
        "test_performance.py"
    ]
    results = []
    for test_file in test_files:
        print(f"\n📋 Запускаем {test_file}...")
        try:
            # Запускаем тест через pytest
            result = subprocess.run([
                sys.executable, "-m", "pytest", test_file, "-v"
            ], capture_output=True, text=True)
            # Проверяем результат
            if result.returncode == 0:
                print(f"✅ {test_file} - ПРОЙДЕН")
                results.append(True)
            else:
                print(f"❌ {test_file} - ПРОВАЛЕН")
                print(result.stdout)
                results.append(False)
        except Exception as e:
            print(f"⚠️  Ошибка при запуске {test_file}: {e}")
            results.append(False)
    # Итоговый результат
    passed_tests = sum(results)
    total_tests = len(results)
    print(f"\n🎯 ИТОГ: {passed_tests}/{total_tests} тестов пройдено")
    if passed_tests == total_tests:
        print("🎉 Все тесты успешно пройдены!")
        return True
    else:
        print("💥 Некоторые тесты не пройдены. Проверьте ошибки.")
        return False


if __name__ == "__main__":
    run_all_tests()
