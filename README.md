# house_pricing_A_webapp

Web app en Streamlit para que el equipo de negocio analice los datos de entrenamiento del modelo de precio de viviendas (Kaggle House Prices) y consulte predicciones.

## Pestañas

| Pestaña | Contenido | Estado |
|---|---|---|
| Dashboard | Indicadores generales de los datos de entrenamiento | Disponible |
| Predicciones | Predicciones de precio mediante `house_pricing_api` | En construcción |
| Usuario | Información general del usuario | En construcción |

## Ejecutar

Desde la raíz del repo, con el entorno conda `env_house_pricing_a`:

```
conda activate env_house_pricing_a
pip install -r requirements.txt
streamlit run app.py
```

La app queda en http://localhost:8501.

## Datos

`data/train.csv` y `data/data_description.txt` son copias de `proyecto_pd/data/raw/` (datos de entrenamiento del modelo).
