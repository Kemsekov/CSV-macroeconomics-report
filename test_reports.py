"""Тесты для модуля отчётов."""

import pytest

from reports import AverageGdpReport, ReportRegistry


class TestAverageGdpReport:
    """Тесты для AverageGdpReport."""

    def test_name(self) -> None:
        """Тестирует свойство name отчёта."""
        report = AverageGdpReport()
        assert report.name == "average-gdp"

    def test_title(self) -> None:
        """Тестирует свойство title отчёта."""
        report = AverageGdpReport()
        assert report.title == "Средний ВВП по странам"

    def test_generate_basic(self) -> None:
        """Тестирует базовую генерацию отчёта."""
        report = AverageGdpReport()
        data = [
            {"country": "USA", "year": "2021", "gdp": "100"},
            {"country": "USA", "year": "2022", "gdp": "200"},
            {"country": "China", "year": "2021", "gdp": "150"},
        ]

        result = report.generate(data)

        assert len(result) == 2
        assert result[0]["country"] == "USA"
        assert result[0]["avg_gdp"] == 150.0
        assert result[1]["country"] == "China"
        assert result[1]["avg_gdp"] == 150.0

    def test_generate_sorted_descending(self) -> None:
        """Тестирует сортировку результатов по убыванию avg_gdp."""
        report = AverageGdpReport()
        data = [
            {"country": "A", "year": "2021", "gdp": "100"},
            {"country": "B", "year": "2021", "gdp": "300"},
            {"country": "C", "year": "2021", "gdp": "200"},
        ]

        result = report.generate(data)

        assert result[0]["country"] == "B"
        assert result[1]["country"] == "C"
        assert result[2]["country"] == "A"

    def test_generate_rounding(self) -> None:
        """Тестирует округление avg_gdp до 2 знаков."""
        report = AverageGdpReport()
        data = [
            {"country": "X", "year": "2021", "gdp": "100"},
            {"country": "X", "year": "2022", "gdp": "101"},
            {"country": "X", "year": "2023", "gdp": "102"},
        ]

        result = report.generate(data)

        assert result[0]["avg_gdp"] == 101.0

    def test_generate_empty_data(self) -> None:
        """Тестирует работу с пустыми данными."""
        report = AverageGdpReport()
        result = report.generate([])
        assert result == []

    def test_generate_single_country(self) -> None:
        """Тестирует одну страну с несколькими годами."""
        report = AverageGdpReport()
        data = [
            {"country": "USA", "year": "2021", "gdp": "100"},
            {"country": "USA", "year": "2022", "gdp": "200"},
            {"country": "USA", "year": "2023", "gdp": "300"},
        ]

        result = report.generate(data)

        assert len(result) == 1
        assert result[0]["country"] == "USA"
        assert result[0]["avg_gdp"] == 200.0


class TestReportRegistry:
    """Тесты для ReportRegistry."""

    def test_register_and_get(self) -> None:
        """Тестирует регистрацию и получение отчёта."""
        registry = ReportRegistry()
        report = AverageGdpReport()
        registry.register(report)

        retrieved = registry.get("average-gdp")
        assert retrieved is report

    def test_get_nonexistent(self) -> None:
        """Тестирует получение несуществующего отчёта."""
        registry = ReportRegistry()
        assert registry.get("unknown") is None

    def test_list_reports(self) -> None:
        """Тестирует список зарегистрированных отчётов."""
        registry = ReportRegistry()
        registry.register(AverageGdpReport())

        reports = registry.list_reports()
        assert "average-gdp" in reports

    def test_register_multiple(self) -> None:
        """Тестирует регистрацию нескольких отчётов."""
        registry = ReportRegistry()
        report1 = AverageGdpReport()
        report2 = AverageGdpReport()

        registry.register(report1)
        registry.register(report2)

        assert len(registry.list_reports()) == 1
