"""Отчёт по среднему ВВП."""

from typing import Any

from reports.base import Report


class AverageGdpReport(Report):
    """Отчёт, показывающий средний ВВП по странам."""

    @property
    def name(self) -> str:
        return "average-gdp"

    @property
    def title(self) -> str:
        return "Средний ВВП по странам"

    def generate(self, data: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """
        Вычисляет средний ВВП для каждой страны.

        Args:
            data: Список словарей с экономическими данными.

        Returns:
            Список словарей с полями country и avg_gdp,
            отсортированный по убыванию avg_gdp.
        """
        country_gdp: dict[str, list[float]] = {}

        for row in data:
            country = row["country"]
            gdp = float(row["gdp"])
            if country not in country_gdp:
                country_gdp[country] = []
            country_gdp[country].append(gdp)

        result = []
        for country, gdp_values in country_gdp.items():
            avg_gdp = sum(gdp_values) / len(gdp_values)
            result.append({"country": country, "avg_gdp": round(avg_gdp, 2)})

        result.sort(key=lambda x: x["avg_gdp"], reverse=True)
        return result
