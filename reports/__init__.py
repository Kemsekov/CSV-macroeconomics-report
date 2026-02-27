"""Модуль отчётов для анализа макроэкономических данных."""

from reports.base import Report, ReportRegistry
from reports.average_gdp import AverageGdpReport

__all__ = ["Report", "ReportRegistry", "AverageGdpReport"]
