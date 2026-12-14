from __future__ import annotations

from database import CountryDatabaseManager
from scraper import scrape_countries


def main() -> None:
    countries = scrape_countries(limit=20)
    database = CountryDatabaseManager("countries.db")
    loaded = database.replace_all_countries(countries)
    print(f"Loaded {loaded} of {len(countries)} first-country records.")
    print(f"Database contains {len(database.get_all_countries())} records.")


if __name__ == "__main__":
    main()
