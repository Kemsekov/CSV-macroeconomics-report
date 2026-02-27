"""Базовые классы для системы отчётов."""

from abc import ABC, abstractmethod
from typing import Any


class Report(ABC):
    """Абстрактный базовый класс для всех отчётов."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Возвращает идентификатор отчёта."""
        pass

    @property
    @abstractmethod
    def title(self) -> str:
        """Возвращает человеко-читаемое название отчёта."""
        pass

    @abstractmethod
    def generate(self, data: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """
        Генерирует отчёт на основе предоставленных данных.

        Args:
            data: Список словарей с экономическими данными.

        Returns:
            Список словарей, представляющих строки отчёта.
        """
        pass


class ReportRegistry:
    """Реестр для управления доступными отчётами."""

    def __init__(self) -> None:
        self._reports: dict[str, Report] = {}

    def register(self, report: Report) -> None:
        """Регистрирует экземпляр отчёта."""
        self._reports[report.name] = report

    def get(self, name: str) -> Report | None:
        """Получает отчёт по имени."""
        return self._reports.get(name)

    def list_reports(self) -> list[str]:
        """Возвращает список всех зарегистрированных отчётов."""
        return list(self._reports.keys())
