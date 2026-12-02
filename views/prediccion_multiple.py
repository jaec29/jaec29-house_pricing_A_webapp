"""Pestaña Predecir varias casas: cuadrícula variables x casas -> POST /predict_multiple_rows.

Cada fila es una de las 30 variables del modelo y cada columna una casa. Cada celda
es su propio control (dropdown o número con mínimo/máximo), por eso no se usa
st.data_editor: este define el tipo por columna y aquí cada columna mezcla tipos.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

from src.api import ApiError, predict_multiple_rows
from src.features import FEATURES, NA, SECTIONS
from src.ui import default_values, format_timestamp, green_button, to_payload

SAMPLE_PATH = Path(__file__).resolve().parents[1] / "data" / "casas_ejemplo.csv"
LABEL_WIDTH = 2.4
HOUSE_WIDTH = 1.5
PLUS_WIDTH = 0.5


@st.cache_data
def sample_houses() -> list[dict]:
    """3 viviendas de ejemplo (test.csv), con "NA" en las categóricas faltantes."""
    sample = pd.read_csv(SAMPLE_PATH)
    houses = []
    for record in sample.to_dict("records"):
        values = {}
        for feature in FEATURES:
            value = record[feature.name]
            if pd.isna(value):
                values[feature.name] = NA if feature.kind == "select" else None
            else:
                values[feature.name] = value if isinstance(value, str) else int(value)
        houses.append(values)
    return houses


def init_state():
    if "casas" not in st.session_state:
        # Cada casa: id visible (1, 2, 3...) y valores iniciales de sus controles.
        st.session_state.casas = [{"id": i, "initial": values} for i, values in enumerate(sample_houses(), start=1)]


def add_house():
    next_id = max(house["id"] for house in st.session_state.casas) + 1
    st.session_state.casas.append({"id": next_id, "initial": default_values()})


def widget_key(house_id: int, name: str) -> str:
    return f"casa{house_id}_{name}"


def render_cell(feature, house: dict, garage_type: str | None):
    key = widget_key(house["id"], feature.name)
    initial = house["initial"][feature.name]
    common = {"label": feature.label, "label_visibility": "collapsed", "help": feature.help}
    if feature.kind == "select":
        codes = list(feature.options)
        return st.selectbox(options=codes, index=codes.index(initial), format_func=feature.options.get, key=key, **common)
    if feature.kind == "count":
        counts = list(range(feature.min_value, feature.max_value + 1))
        return st.selectbox(options=counts, index=counts.index(initial), key=key, **common)
    if feature.name == "GarageYrBlt" and garage_type == NA:
        st.number_input(value=None, disabled=True, placeholder="No aplica", key=f"{key}_no_aplica", **common)
        return None
    return st.number_input(
        min_value=feature.min_value,
        max_value=feature.max_value,
        value=initial,
        step=1,
        placeholder="Requerido",
        key=key,
        **common,
    )


@st.dialog("Resultado de las predicciones", width="medium")
def show_results(house_ids: list[int], results: list[dict]):
    for i, (house_id, result) in enumerate(zip(house_ids, results)):
        if i:
            st.divider()
        st.subheader(f"Casa {house_id}")
        st.metric("Precio de venta estimado", f"${result['prediction']:,.2f}")
        st.caption(f"Solicitada el {format_timestamp(result['timestamp'])}")


def render():
    st.title("Predecir varias casas")
    st.caption(
        "Cada columna es una casa y cada fila una característica. Ajusta los valores, marca **Incluir** en las "
        "casas que quieres predecir y usa **➕** para agregar otra casa."
    )
    init_state()
    houses = st.session_state.casas
    spec = [LABEL_WIDTH] + [HOUSE_WIDTH] * len(houses) + [PLUS_WIDTH]

    # Encabezado: nombre de cada casa con su casilla Incluir, y el ➕ a la derecha de la última.
    header = st.columns(spec, vertical_alignment="bottom")
    header[0].markdown("**Característica**")
    included = {}
    for col, house in zip(header[1:-1], houses):
        col.markdown(f"**Casa {house['id']}**")
        included[house["id"]] = col.checkbox("Incluir", value=True, key=widget_key(house["id"], "incluir"))
    if header[-1].button("➕", key="agregar_casa", help="Agregar una casa"):
        add_house()
        st.rerun()

    values = {house["id"]: {} for house in houses}
    for section in SECTIONS:
        st.markdown(f"##### {section}")
        for feature in (f for f in FEATURES if f.section == section):
            row = st.columns(spec, vertical_alignment="center")
            row[0].markdown(feature.label, help=feature.help)
            for col, house in zip(row[1:-1], houses):
                with col:
                    garage_type = values[house["id"]].get("GarageType")
                    values[house["id"]][feature.name] = render_cell(feature, house, garage_type)

    selected = [house["id"] for house in houses if included[house["id"]]]
    n = len(selected)
    green_button("predecir_varias")
    _, button_col = st.columns([3, 1])
    clicked = button_col.button(
        f"Predecir {n} casa{'s' if n != 1 else ''}",
        key="predecir_varias",
        disabled=n == 0,
        width="stretch",
    )
    if not clicked:
        return

    incomplete = [
        house_id
        for house_id in selected
        if any(v is None for name, v in values[house_id].items() if name != "GarageYrBlt")
    ]
    if incomplete:
        houses_text = (
            f"la casa {incomplete[0]}" if len(incomplete) == 1 else f"las casas {', '.join(map(str, incomplete))}"
        )
        st.warning(f"Completa todos los valores de {houses_text} antes de predecir.")
        return

    rows = [to_payload(values[house_id]) for house_id in selected]
    with st.spinner(f"Calculando {n} predicciones..."):
        try:
            results = predict_multiple_rows(rows)
        except ApiError as exc:
            st.error(str(exc))
            return
    show_results(selected, results)
