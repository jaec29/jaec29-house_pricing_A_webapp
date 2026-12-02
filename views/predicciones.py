"""Pestaña Predecir precio de una casa: formulario de una vivienda -> POST /predict_one_row."""

import streamlit as st

from src.api import ApiError, predict_one_row
from src.features import FEATURES, NA, SECTIONS
from src.ui import default_values, format_timestamp, green_button, to_payload


def render_input(feature, default, values: dict):
    if feature.kind == "select":
        codes = list(feature.options)
        return st.selectbox(
            feature.label,
            codes,
            index=codes.index(default),
            format_func=feature.options.get,
            help=feature.help,
            key=feature.name,
        )
    if feature.kind == "count":
        counts = list(range(feature.min_value, feature.max_value + 1))
        return st.selectbox(feature.label, counts, index=counts.index(default), help=feature.help, key=feature.name)
    # Sin garaje, el año del garaje no aplica y se envía vacío (como en los datos de entrenamiento).
    if feature.name == "GarageYrBlt" and values.get("GarageType") == NA:
        st.slider(
            f"{feature.label} (no aplica)",
            feature.min_value,
            feature.max_value,
            default,
            disabled=True,
            help=feature.help,
            key=f"{feature.name}_no_aplica",
        )
        return None
    return st.slider(
        feature.label,
        feature.min_value,
        feature.max_value,
        default,
        step=1,
        help=feature.help,
        key=feature.name,
    )


@st.dialog("Resultado de la predicción")
def show_result(result: dict):
    st.metric("Precio de venta estimado", f"${result['prediction']:,.2f}")
    st.caption(f"Solicitada el {format_timestamp(result['timestamp'])}")


def render():
    st.title("Predecir precio de una casa")
    st.caption(
        "Ingresa las características de la vivienda y presiona **Predecir** para estimar su precio de venta. "
        "Los valores iniciales son los más comunes en los datos de entrenamiento. "
        "Usa el triángulo de cada sección para ocultarla o desplegarla."
    )
    green_button("predecir")

    defaults = default_values()
    values = {}
    for section in SECTIONS:
        # Los campos de una sección oculta conservan su valor y se envían igual al API.
        with st.expander(f"**{section}**", expanded=True):
            features = [f for f in FEATURES if f.section == section]
            columns = st.columns(3)
            for i, feature in enumerate(features):
                with columns[i % 3]:
                    values[feature.name] = render_input(feature, defaults[feature.name], values)

    if st.button("Predecir", key="predecir", width="stretch"):
        with st.spinner("Calculando predicción..."):
            try:
                result = predict_one_row(to_payload(values))
            except ApiError as exc:
                st.error(str(exc))
                return
        show_result(result)
