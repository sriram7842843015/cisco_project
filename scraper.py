from __future__ import annotations

import re
from typing import List

import requests
from bs4 import BeautifulSoup


TARGET_URL = "https://www.scrapethissite.com/pages/simple/"


def parse_integer(value: str) -> int:
    digits = re.sub(r"[^\d]", "", value)
    if not digits:
        raise ValueError(f"Cannot convert population value: {value!r}")
    return int(digits)


def parse_float(value: str) -> float:
    number = re.sub(r"[^\d.]", "", value)
    if not number:
        raise ValueError(f"Cannot convert area value: {value!r}")
    return float(number)


def normalize_country_name(value: str) -> str:
    return value.replace("\ufffd", "Å")


def scrape_countries(limit: int = 20) -> List[dict]:
    response = requests.get(TARGET_URL, timeout=30)
    response.raise_for_status()
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.content, "html.parser", from_encoding="utf-8")
    country_cards = soup.select("div.country")[:limit]
    countries = []

    for card in country_cards:
        name_element = card.select_one(".country-name")
        capital_element = card.select_one(".country-capital")
        population_element = card.select_one(".country-population")
        area_element = card.select_one(".country-area")

        if not all((name_element, capital_element, population_element, area_element)):
            continue

        countries.append(
            {
                "country_name": normalize_country_name(name_element.get_text(strip=True)),
                "capital": capital_element.get_text(strip=True),
                "population": parse_integer(population_element.get_text(strip=True)),
                "area": parse_float(area_element.get_text(strip=True)),
            }
        )

    if not countries:
        raise RuntimeError("No country records were found on the target page")

    return countries
