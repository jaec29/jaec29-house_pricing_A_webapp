# house_pricing_A_webapp

Web app en Streamlit para que el equipo de negocio analice los datos de entrenamiento del modelo de precio de viviendas (Kaggle House Prices) y consulte predicciones.

## Pestañas

| Pestaña | Contenido | Estado |
|---|---|---|
| Dashboard | Indicadores generales de los datos de entrenamiento | Disponible |
| Predecir precio de una casa | Formulario por secciones plegables con las 30 variables del modelo; el botón **Predecir** llama a `POST /predict_one_row` de `house_pricing_api` y muestra el precio y la fecha (hora de Guatemala) en un modal | Disponible |
| Predecir varias casas | Cuadrícula con las 30 variables como filas y una columna por casa (inicia con 3 casas de ejemplo; **➕** a la derecha agrega otra; casilla **Incluir** por casa). El botón **Predecir N casas** llama a `POST /predict_multiple_rows` y muestra en un modal el precio y la fecha de cada casa | Disponible |
| Usuario | Información general del usuario | En construcción |

## Ejecutar

Desde la raíz del repo, con el entorno conda `env_house_pricing_a`:

```
conda activate env_house_pricing_a
pip install -r requirements.txt
streamlit run app.py
```

La app queda en http://localhost:8501.

Las pestañas de predicción necesitan `house_pricing_api` en ejecución. Por defecto lo busca en `http://localhost:3000` (endpoint `POST /predict_one_row`); para otra dirección, definir la variable de entorno `API_URL` antes de iniciar la app (PowerShell: `$env:API_URL = "http://host:puerto"`).

## Datos

`data/train.csv` y `data/data_description.txt` son copias de `proyecto_pd/data/raw/` (datos de entrenamiento del modelo). `data/casas_ejemplo.csv` tiene 3 viviendas de `test.csv` (Id 1461, 1466 y 1471) con las 30 variables, usadas como ejemplo en Predecir varias casas.
