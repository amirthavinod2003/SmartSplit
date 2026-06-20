# map_utils.py

import requests
import streamlit as st


@st.cache_data(show_spinner=False)
def get_coordinates(destination: str):
    """
    Get latitude and longitude using OpenStreetMap Nominatim API
    """
    try:
        url = "https://nominatim.openstreetmap.org/search"

        params = {
            "q": destination,
            "format": "json",
            "limit": 1
        }

        headers = {
            "User-Agent": "SmartSplit-App"
        }

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        if response.status_code != 200:
            return None, f"Map API error: {response.status_code}"

        data = response.json()

        if not data:
            return None, "Location not found."

        lat = float(data[0]["lat"])
        lon = float(data[0]["lon"])

        return (lat, lon), None

    except Exception as e:
        return None, str(e)


def show_destination_map(destination: str):
    """
    Display map in Streamlit
    """
    coords, error = get_coordinates(destination)

    if error:
        st.error(f"Map error: {error}")
        return

    if coords:
        lat, lon = coords

        st.map(
            {
                "lat": [lat],
                "lon": [lon]
            },
            zoom=10
        )

