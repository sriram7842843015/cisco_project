from pydantic import BaseModel, Field


class CountryCreate(BaseModel):
    country_name: str = Field(min_length=1)
    capital: str = Field(min_length=1)
    population: int = Field(ge=0)
    area: float = Field(ge=0)


class CountryUpdate(BaseModel):
    capital: str = Field(min_length=1)
    population: int = Field(ge=0)
    area: float = Field(ge=0)
