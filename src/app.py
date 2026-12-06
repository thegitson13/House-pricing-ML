from pathlib import Path
from joblib import load
import streamlit as st
import pandas as pd

MODEL_PATH = Path(__file__).parent / "apartment-search.joblib"

st.title("Apartment Search")
st.caption("Simple educational search project")

if not MODEL_PATH.exists():
    st.error("File apartment-search.joblib is missing.")
    st.stop()

saved = load(MODEL_PATH)

preprocessor = saved["preprocessor"]
search_model = saved["search_model"]
apartments = saved["apartments"]

conditions = {
    "In need of renovation": "needs_renovation",
    "Good": "good",
    "Renovated": "renovated",
}

building_types = {
    "Block of flats": "apartment_block",
    "Modern apartment": "modern_apartment",
    "Tenement": "tenement",
}

with st.form("apartment_form"):
    area = st.slider(
        "Apartment area", min_value=19.0, max_value=115.5, value=50.0
    )
    rooms = st.number_input(
        "Number of rooms", min_value=1, max_value=5, value=2
    )
    district = st.selectbox(
        "Select district",
        ["Centrum", "Polnoc", "Poludnie", "Wschod", "Zachod"]
    )
    floor = st.number_input(
        "Select floor - 0 means the ground floor", min_value=0, max_value=12, value=2
    )
    building_floors = st.number_input(
        "Number of building floors", min_value=2, max_value=12, value=2
    )
    year = st.slider(
        "Select year", min_value=1930, max_value=2025, value=2000
    )
    condition = st.selectbox("Condition of the apartment", list(conditions.keys()))
    building_type = st.selectbox("Building type", list(building_types.keys()))

    elevator = st.checkbox("Elevator")
    balcony = st.checkbox("Balcony")
    parking = st.checkbox("Parking place")

    is_center = district == "Centrum"
    distance = st.number_input(
        "Distance", min_value=0.0, max_value=14.0, value=1.5 if is_center else 5.0, disabled=is_center,
    )

    submitted = st.form_submit_button(label="Submit")

if submitted:
    if floor > building_floors:
        st.error("Floor cannot be greater than building floors.")
    else:
        apartment = pd.DataFrame([{
            "area_m2": area,
            "rooms": rooms,
            "district": district,
            "floor": floor,
            "building_floors": building_floors,
            "year_built": year,
            "condition": conditions[condition],
            "building_type": building_types[building_type],
            "has_elevator": int(elevator),
            "has_balcony": int(balcony),
            "has_parking": int(parking),
            "distance_to_center_km": distance,
        }])

        query_features = preprocessor.transform(apartment)

        distances, positions = search_model.kneighbors(
            query_features,
            n_neighbors=min(5, len(apartments)),
        )

        results = apartments.iloc[positions[0]].copy()
        results["distance"] = distances[0]

        typical_price = results["price_pln"].median()
        st.metric("Estimated apartment price",f"{typical_price:,.0f} zł")

        st.subheader("Similar apartments")

        st.dataframe(
            results[[
                "area_m2",
                "rooms",
                "district",
                "condition",
                "price_pln",
            ]],
            hide_index=True,
        )
