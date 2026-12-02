"""Web app de análisis de precios de vivienda (House Prices).

Ejecutar desde la raíz del repo:
    streamlit run app.py
"""

import streamlit as st
from streamlit_option_menu import option_menu

from views import dashboard, prediccion_multiple, predicciones, usuario

st.set_page_config(page_title="House Pricing", page_icon="🏠", layout="wide")

# Opción del menú -> (ícono de Bootstrap Icons, función que dibuja la pestaña)
PAGES = {
    "Dashboard": ("bar-chart-line-fill", dashboard.render),
    "Predecir precio de una casa": ("house-fill", predicciones.render),
    "Predecir varias casas": ("houses-fill", prediccion_multiple.render),
    "Usuario": ("person-circle", usuario.render),
}

ACCENT = "#16a34a"  # mismo verde del botón Predecir

with st.sidebar:
    selected = option_menu(
        menu_title="House Pricing",
        menu_icon="buildings-fill",
        options=list(PAGES),
        icons=[icon for icon, _ in PAGES.values()],
        default_index=0,
        key="menu",
        styles={
            "container": {"padding": "8px", "border-radius": "12px"},
            "menu-title": {"font-size": "26px", "font-weight": "700", "padding": "8px 12px"},
            "menu-icon": {"font-size": "26px", "color": ACCENT},
            "icon": {"font-size": "22px"},
            "nav-link": {
                "font-size": "18px",
                "padding": "14px 16px",
                "margin": "6px 0",
                "border-radius": "10px",
                "--hover-color": "rgba(22, 163, 74, 0.15)",
            },
            "nav-link-selected": {"background-color": ACCENT, "font-weight": "600"},
        },
    )

PAGES[selected][1]()
