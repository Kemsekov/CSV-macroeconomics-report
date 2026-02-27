# Анализ макроэкономических данных

CLI-инструмент для анализа макроэкономических данных из CSV-файлов и генерации отчётов.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

```bash
python main.py --files <csv-файлы> --report <имя-отчёта>
```

### Аргументы

- `--files`: Один или несколько CSV-файлов с экономическими данными (обязательно)
- `--report`: Тип отчёта для генерации (обязательно)

### Пример

```bash
python main.py --files data/economic1.csv data/economic2.csv --report average-gdp
```

## Доступные отчёты

### average-gdp

Показывает средний ВВП по странам за все годы в данных, отсортированный по убыванию ВВП.

## Добавление новых отчётов

Архитектура позволяет легко добавлять новые отчёты:

1. Создайте новый класс в `reports/`, наследующийся от `Report`
2. Реализуйте свойства `name`, `title` и метод `generate()`
3. Зарегистрируйте отчёт в `main.create_registry()`

Пример:

```python
# reports/unemployment.py
from reports.base import Report

class UnemploymentReport(Report):
    @property
    def name(self) -> str:
        return "unemployment"
    
    @property
    def title(self) -> str:
        return "Безработица по странам"
    
    def generate(self, data):
        # реализация
        pass
```

Затем зарегистрируйте в `main.py`:

```python
from reports.unemployment import UnemploymentReport

def create_registry() -> ReportRegistry:
    registry = ReportRegistry()
    registry.register(AverageGdpReport())
    registry.register(UnemploymentReport())  # Добавляем новый отчёт
    return registry
```

## Запуск тестов

```bash
pytest
```

С покрытием:

```bash
pytest --cov=. --cov-report=term-missing
```
