"""Utilidades compartidas por las pestañas de predicción."""

from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

from src.data import load_train
from src.features import CONTINUOUS, FEATURES, NA

TIMEZONE = ZoneInfo("America/Guatemala")
MONTHS = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]
GREEN = "#16a34a"
GREEN_DARK = "#15803d"


def format_timestamp(value: str) -> str:
    """'2026-12-02T00:36:47.59Z' -> '1 de diciembre de 2026, 18:36:47 (hora de Guatemala)'."""
    local = datetime.fromisoformat(value).astimezone(TIMEZONE)
    return f"{local.day} de {MONTHS[local.month - 1]} de {local.year}, {local:%H:%M:%S} (hora de Guatemala)"


def green_button(key: str):
    """Pinta de verde el botón de Streamlit con esa key."""
    selector = f".st-key-{key} button"
    st.markdown(
        f"""<style>
        {selector} {{background-color: {GREEN}; border-color: {GREEN}; color: #ffffff;}}
        {selector}:hover, {selector}:active, {selector}:focus:not(:active) {{
            background-color: {GREEN_DARK}; border-color: {GREEN_DARK}; color: #ffffff;
        }}
        </style>""",
        unsafe_allow_html=True,
    )


@st.cache_data
def default_values() -> dict:
    """Valor inicial de cada variable: mediana (continuas) o valor más frecuente (resto) de train.csv."""
    df = load_train()
    defaults = {}
    for feature in FEATURES:
        column = df[feature.name]
        if feature.name in CONTINUOUS:
            value = column.median()
        else:
            value = column.mode(dropna=False).iloc[0]
        if pd.isna(value):
            defaults[feature.name] = NA
        else:
            defaults[feature.name] = value if isinstance(value, str) else int(round(value))
    return defaults


def to_payload(values: dict) -> dict:
    """Fila para el API: el código "NA" y los vacíos se envían como null; números como int de Python."""
    payload = {}
    for name, value in values.items():
        if value is None or value == NA or (not isinstance(value, str) and pd.isna(value)):
            payload[name] = None
        elif isinstance(value, str):
            payload[name] = value
        else:
            payload[name] = int(value)
    # Sin garaje, el año del garaje no aplica (como en los datos de entrenamiento).
    if payload.get("GarageType") is None and "GarageYrBlt" in payload:
        payload["GarageYrBlt"] = None
    return payload
