# Country Data Pipeline & Analytics

This project scrapes the first 20 countries from Scrapethissite, stores them in SQLite,
exposes CRUD endpoints with FastAPI, exports them with a Python client, and creates a
population-versus-area scatter plot.

## Setup

```powershell
cd C:\Users\Admin\Downloads\pythonproject
.\envir\Scripts\python.exe -m pip install -r requirements.txt
.\envir\Scripts\python.exe setup_project.py
```

## Run the API

```powershell
.\envir\Scripts\python.exe -m uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs` for Swagger documentation.

## Export and visualize

With the API running:

```powershell
.\envir\Scripts\python.exe client.py
.\envir\Scripts\python.exe visualize.py
```

The generated files are `exported_countries.csv` and `population_vs_area.png`.
