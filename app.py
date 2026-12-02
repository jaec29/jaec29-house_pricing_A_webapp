"""Web app de análisis de precios de vivienda (House Prices).

Ejecutar desde la raíz del repo:
    streamlit run app.py
"""

import streamlit as st

from views import dashboard, predicciones, usuario

st.set_page_config(page_title="House Pricing", page_icon="🏠", layout="wide")

PAGES = {
    "Dashboard": dashboard.render,
    "Predicciones": predicciones.render,
    "Usuario": usuario.render,
}

with st.sidebar:
    st.title("🏠 House Pricing")
    selected = st.radio("Menú", list(PAGES), label_visibility="collapsed")

PAGES[selected]()
