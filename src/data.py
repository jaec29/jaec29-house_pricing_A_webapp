"""Carga de los datos de entrenamiento del modelo."""

from pathlib import Path

import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "train.csv"


@st.cache_data
def load_train() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)
