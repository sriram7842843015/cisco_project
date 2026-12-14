from pathlib import Path
import tempfile

from fastapi.testclient import TestClient

from app import app
from database import CountryDatabaseManager


def test_database_crud() -> None:
    with tempfile.TemporaryDirectory() as directory:
        db_path = str(Path(directory) / "test.db")
        database = CountryDatabaseManager(db_path)

        assert database.create_country("Testland", "Test City", 100, 25.5)
        assert database.get_country("Testland")["capital"] == "Test City"
        assert len(database.get_all_countries()) == 1

        assert database.update_country("Testland", "New City", 200, 30.0)
        assert database.get_country("Testland")["population"] == 200
        assert database.delete_country("Testland")
        assert database.get_country("Testland") is None


def test_api_crud() -> None:
    client = TestClient(app)

    payload = {
        "country_name": "API Testland",
        "capital": "Test Capital",
        "population": 123,
        "area": 456.0,
    }

    response = client.post("/countries", json=payload)
    assert response.status_code in (201, 409)

    response = client.get("/countries/API Testland")
    assert response.status_code == 200

    response = client.put(
        "/countries/API Testland",
        json={"capital": "Updated Capital", "population": 456, "area": 789.0},
    )
    assert response.status_code == 200

    response = client.delete("/countries/API Testland")
    assert response.status_code == 204
