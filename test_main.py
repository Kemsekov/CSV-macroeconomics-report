"""Тесты для основного CLI-модуля."""

import csv
import io
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

import main
from reports import AverageGdpReport, ReportRegistry


class TestParseArgs:
    """Тесты для разбора аргументов."""

    def test_files_required(self) -> None:
        """Тестирует, что --files обязателен."""
        with pytest.raises(SystemExit):
            main.parse_args()

    def test_report_required(self) -> None:
        """Тестирует, что --report обязателен."""
        with patch.object(sys, "argv", ["main.py", "--files", "test.csv"]):
            with pytest.raises(SystemExit):
                main.parse_args()

    def test_parse_valid_args(self) -> None:
        """Тестирует разбор корректных аргументов."""
        with patch.object(
            sys, "argv", ["main.py", "--files", "a.csv", "b.csv", "--report", "average-gdp"]
        ):
            args = main.parse_args()
            assert args.files == ["a.csv", "b.csv"]
            assert args.report == "average-gdp"


class TestReadCsvFiles:
    """Тесты для чтения CSV-файлов."""

    def test_read_single_file(self, tmp_path: Path) -> None:
        """Тестирует чтение одного CSV-файла."""
        csv_file = tmp_path / "test.csv"
        csv_file.write_text("country,gdp\nUSA,100\n")

        data = main.read_csv_files([str(csv_file)])

        assert len(data) == 1
        assert data[0]["country"] == "USA"
        assert data[0]["gdp"] == "100"

    def test_read_multiple_files(self, tmp_path: Path) -> None:
        """Тестирует чтение нескольких CSV-файлов."""
        file1 = tmp_path / "test1.csv"
        file2 = tmp_path / "test2.csv"
        file1.write_text("country,gdp\nUSA,100\n")
        file2.write_text("country,gdp\nChina,200\n")

        data = main.read_csv_files([str(file1), str(file2)])

        assert len(data) == 2

    def test_file_not_found(self) -> None:
        """Тестирует обработку несуществующего файла."""
        with pytest.raises(SystemExit):
            main.read_csv_files(["nonexistent.csv"])

    def test_read_file_with_all_columns(self, tmp_path: Path) -> None:
        """Тестирует чтение файла со всеми ожидаемыми колонками."""
        csv_file = tmp_path / "test.csv"
        content = "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        content += "USA,2021,100,2.0,3.0,4.0,300,North America\n"
        csv_file.write_text(content)

        data = main.read_csv_files([str(csv_file)])

        assert data[0]["year"] == "2021"
        assert data[0]["gdp_growth"] == "2.0"
        assert data[0]["continent"] == "North America"


class TestCreateRegistry:
    """Тесты для создания реестра."""

    def test_registry_contains_average_gdp(self) -> None:
        """Тестирует, что реестр содержит отчёт average-gdp."""
        registry = main.create_registry()
        report = registry.get("average-gdp")
        assert isinstance(report, AverageGdpReport)


class TestMain:
    """Интеграционные тесты для функции main."""

    def test_main_success(self, tmp_path: Path) -> None:
        """Тестирует успешное выполнение main."""
        csv_file = tmp_path / "test.csv"
        content = "country,year,gdp\nUSA,2021,100\nUSA,2022,200\nChina,2021,150\n"
        csv_file.write_text(content)

        with patch.object(
            sys, "argv", ["main.py", "--files", str(csv_file), "--report", "average-gdp"]
        ):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                main.main()
                output = mock_stdout.getvalue()
                assert "USA" in output
                assert "avg_gdp" in output

    def test_main_unknown_report(self, tmp_path: Path) -> None:
        """Тестирует main с неизвестным типом отчёта."""
        csv_file = tmp_path / "test.csv"
        csv_file.write_text("country,gdp\nUSA,100\n")

        with patch.object(
            sys, "argv", ["main.py", "--files", str(csv_file), "--report", "unknown"]
        ):
            with pytest.raises(SystemExit):
                main.main()

    def test_main_empty_file(self, tmp_path: Path) -> None:
        """Тестирует main с пустым CSV-файлом (только заголовки)."""
        csv_file = tmp_path / "test.csv"
        csv_file.write_text("country,year,gdp\n")

        with patch.object(
            sys, "argv", ["main.py", "--files", str(csv_file), "--report", "average-gdp"]
        ):
            with pytest.raises(SystemExit):
                main.main()
