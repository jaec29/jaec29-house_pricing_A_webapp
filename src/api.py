"""Cliente de house_pricing_api."""

import os

import requests

API_URL = os.getenv("API_URL", "http://localhost:3000").rstrip("/")
TIMEOUT_SECONDS = 30


class ApiError(Exception):
    """Error al llamar al API, con un mensaje apto para mostrar al usuario."""


def _post(path: str, payload):
    url = f"{API_URL}{path}"
    try:
        response = requests.post(url, json=payload, timeout=TIMEOUT_SECONDS)
    except requests.ConnectionError as exc:
        raise ApiError(f"No se pudo conectar con el API en {API_URL}. Verifica que esté en ejecución.") from exc
    except requests.Timeout as exc:
        raise ApiError(f"El API no respondió en {TIMEOUT_SECONDS} segundos.") from exc
    if response.status_code != 200:
        raise ApiError(f"El API respondió con error {response.status_code}: {response.text[:300]}")
    return response.json()


def predict_one_row(row: dict) -> dict:
    """POST /predict_one_row. Devuelve {"prediction", "timestamp"}."""
    return _post("/predict_one_row", row)


def predict_multiple_rows(rows: list[dict]) -> list[dict]:
    """POST /predict_multiple_rows. Devuelve [{"uuid", "prediction", "timestamp"}] en el orden de entrada."""
    return _post("/predict_multiple_rows", rows)
