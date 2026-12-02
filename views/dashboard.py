"""Pestaña Dashboard: analítica de los datos de entrenamiento del modelo."""

import streamlit as st

from src.data import load_train


def _usd(value: float) -> str:
    return f"${value:,.0f}"


def render():
    st.title("Dashboard")
    st.caption("Analítica de las ventas de viviendas usadas para entrenar el modelo de precio (Ames, Iowa).")

    df = load_train()
    price = df["SalePrice"]
    price_per_sqft = price / df["GrLivArea"]

    st.subheader("Indicadores generales")
    col1, col2, col3 = st.columns(3)
    col1.metric("Viviendas vendidas", f"{len(df):,}")
    col2.metric("Precio mediano", _usd(price.median()))
    col3.metric("Precio promedio", _usd(price.mean()))

    col4, col5, col6 = st.columns(3)
    col4.metric("Precio mínimo", _usd(price.min()))
    col5.metric("Precio máximo", _usd(price.max()))
    col6.metric(
        "Precio mediano por pie²",
        _usd(price_per_sqft.median()),
        help="Mediana de SalePrice / GrLivArea (área habitable sobre el nivel del suelo).",
    )

    st.caption(f"Ventas registradas entre {df['YrSold'].min()} y {df['YrSold'].max()}.")
