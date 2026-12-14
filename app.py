from fastapi import FastAPI, HTTPException, status

from database import CountryDatabaseManager
from models import CountryCreate, CountryUpdate


app = FastAPI(title="Country Data API")
database = CountryDatabaseManager("countries.db")


@app.get("/countries")
def get_countries() -> list[dict]:
    return database.get_all_countries()


@app.get("/countries/{country_name}")
def get_country(country_name: str) -> dict:
    country = database.get_country(country_name)
    if country is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return country


@app.post("/countries", status_code=status.HTTP_201_CREATED)
def create_country(country: CountryCreate) -> dict:
    created = database.create_country(
        country.country_name,
        country.capital,
        country.population,
        country.area,
    )
    if created is None:
        raise HTTPException(status_code=409, detail="Country already exists")
    return created


@app.put("/countries/{country_name}")
def update_country(country_name: str, country: CountryUpdate) -> dict:
    updated = database.update_country(
        country_name,
        country.capital,
        country.population,
        country.area,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return updated


@app.delete("/countries/{country_name}", status_code=status.HTTP_204_NO_CONTENT)
def delete_country(country_name: str) -> None:
    if not database.delete_country(country_name):
        raise HTTPException(status_code=404, detail="Country not found")
