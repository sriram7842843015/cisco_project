from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Optional


class CountryDatabaseManager:
    def __init__(self, db_path: str = "countries.db") -> None:
        self.db_path = str(Path(db_path).resolve())
        self._create_table()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _create_table(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS countries (
                    country_name TEXT PRIMARY KEY,
                    capital TEXT NOT NULL,
                    population INTEGER NOT NULL,
                    area REAL NOT NULL
                )
                """
            )

    def create_country(
        self, country_name: str, capital: str, population: int, area: float
    ) -> Optional[dict]:
        try:
            with self._connect() as connection:
                connection.execute(
                    """
                    INSERT INTO countries (country_name, capital, population, area)
                    VALUES (?, ?, ?, ?)
                    """,
                    (country_name, capital, population, area),
                )
        except sqlite3.IntegrityError:
            return None

        return self.get_country(country_name)

    def get_country(self, country_name: str) -> Optional[dict]:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM countries WHERE country_name = ?", (country_name,)
            ).fetchone()
        return dict(row) if row else None

    def get_all_countries(self) -> list[dict]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM countries ORDER BY country_name"
            ).fetchall()
        return [dict(row) for row in rows]

    def update_country(
        self, country_name: str, capital: str, population: int, area: float
    ) -> Optional[dict]:
        with self._connect() as connection:
            cursor = connection.execute(
                """
                UPDATE countries
                SET capital = ?, population = ?, area = ?
                WHERE country_name = ?
                """,
                (capital, population, area, country_name),
            )
        if cursor.rowcount == 0:
            return None
        return self.get_country(country_name)

    def delete_country(self, country_name: str) -> bool:
        with self._connect() as connection:
            cursor = connection.execute(
                "DELETE FROM countries WHERE country_name = ?", (country_name,)
            )
        return cursor.rowcount > 0

    def replace_all_countries(self, countries: list[dict]) -> int:
        with self._connect() as connection:
            connection.execute("DELETE FROM countries")
            connection.executemany(
                """
                INSERT INTO countries (country_name, capital, population, area)
                VALUES (?, ?, ?, ?)
                """,
                [
                    (
                        country["country_name"],
                        country["capital"],
                        country["population"],
                        country["area"],
                    )
                    for country in countries
                ],
            )
        return len(countries)
