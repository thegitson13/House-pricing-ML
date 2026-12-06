from pathlib import Path
import pandas as pd

class Data:

    def __init__(self, path=None):
        if path is None:
            path = Path(__file__).parent.parent / "data/apartment-prices.csv"
        self.path = Path(path)

    def load_data(self):
        housing_data = pd.read_csv(self.path)
        self.validate_data(housing_data)
        return housing_data

    def validate_data(self, apartments):
        required = {
            "id", "area_m2", "rooms", "district",
            "floor", "building_floors", "year_built",
            "condition", "building_type", "has_elevator",
            "has_balcony", "has_parking", "distance_to_center_km",
            "price_pln"
        }

        missing = required.difference(apartments.columns)

        if missing:
            raise ValueError(f"Missing column: {missing}")

        if apartments["id"].isna().any():
            raise ValueError(f"Some houses lack ID numbers")

        if (apartments["area_m2"] <= 0).any():
            raise ValueError(f"Some houses have incorrect area m2")

        if (apartments["floor"] > apartments["building_floors"]).any():
            raise ValueError(f"Some apartments are on a higher floor than the building itself has")

        if apartments["id"].duplicated().any():
            raise ValueError(f"Some houses share the same ID")

