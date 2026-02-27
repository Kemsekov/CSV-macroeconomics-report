#!/usr/bin/env python3
"""CLI-скрипт для анализа макроэкономических данных."""

import argparse
import csv
import sys
from pathlib import Path

from tabulate import tabulate

from reports import AverageGdpReport, ReportRegistry


def create_registry() -> ReportRegistry:
    """Создаёт и заполняет реестр отчётов."""
    registry = ReportRegistry()
    registry.register(AverageGdpReport())
    return registry


def read_csv_files(file_paths: list[str]) -> list[dict[str, str]]:
    """
    Читает и объединяет данные из нескольких CSV-файлов.

    Args:
        file_paths: Список путей к CSV-файлам.

    Returns:
        Объединённый список словарей из всех файлов.
    """
    all_data: list[dict[str, str]] = []

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            print(f"Ошибка: Файл не найден: {file_path}", file=sys.stderr)
            sys.exit(1)

        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            all_data.extend(list(reader))

    return all_data


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Анализ макроэкономических данных и генерация отчётов."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV-файлам с экономическими данными",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Тип отчёта для генерации (например, average-gdp)",
    )

    return parser.parse_args()


def main() -> None:
    """Точка входа приложения."""
    args = parse_args()

    registry = create_registry()
    report = registry.get(args.report)

    if report is None:
        available = ", ".join(registry.list_reports())
        print(
            f"Ошибка: Неизвестный отчёт '{args.report}'. Доступные: {available}",
            file=sys.stderr,
        )
        sys.exit(1)

    data = read_csv_files(args.files)

    if not data:
        print("Ошибка: В предоставленных файлах не найдено данных", file=sys.stderr)
        sys.exit(1)

    report_data = report.generate(data)

    if not report_data:
        print("Ошибка: Отчёт не сгенерировал данных", file=sys.stderr)
        sys.exit(1)

    headers = report_data[0].keys()
    rows = [list(row.values()) for row in report_data]

    print(tabulate(rows, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    main()
