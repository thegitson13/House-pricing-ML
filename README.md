# Apartment Search

A Python project for searching apartments or estimating apartment prices.

## Project structure

- `data/` — project data
- `src/` — source code
- `src/app.py` — possible application entry point
- `src/build_index.py` — script related to building the search index
- `src/data.py` — data handling
- `src/features.py` — apartment feature preparation
- `src/search.py` — search logic
- `src/apartment-search.joblib` — saved model or search index

These file descriptions are based on their names and should be confirmed by checking the source code.

## Dataset

The `apartment-prices.csv` file contains apartment data, including:

- `area_m2` — apartment area in square meters
- `rooms` — number of rooms
- `district` — district
- `floor` — floor number
- `year_built` — year the building was built
- `has_elevator`, `has_balcony`, `has_parking` — available amenities
- `distance_to_center_km` — distance from the city center
- `price_pln` — price in Polish złoty

## Getting started

Instructions will be added after confirming the project dependencies and how to run the application.

## Technologies

- Python
- pandas — loading and processing data
- scikit-learn — preprocessing, text vectorization, machine learning models, and nearest-neighbor search
- joblib — saving the trained model or search index
