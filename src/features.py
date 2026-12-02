"""Catálogo de las 30 variables que usa el modelo, con etiquetas en español.

Los códigos (p. ej. "TA", "Attchd") son los del dataset y se envían tal cual al
API. El código "NA" (sin sótano, sin garaje, etc.) se envía como null, igual que
los faltantes con los que se entrenó el modelo. Solo se ofrecen los códigos
presentes en train.csv.
"""

from dataclasses import dataclass, field

NA = "NA"

QUALITY = {"Ex": "Excelente", "Gd": "Buena", "TA": "Típica / promedio", "Fa": "Regular", "Po": "Mala"}

NEIGHBORHOODS = {
    "Blmngtn": "Bloomington Heights",
    "Blueste": "Bluestem",
    "BrDale": "Briardale",
    "BrkSide": "Brookside",
    "ClearCr": "Clear Creek",
    "CollgCr": "College Creek",
    "Crawfor": "Crawford",
    "Edwards": "Edwards",
    "Gilbert": "Gilbert",
    "IDOTRR": "Iowa DOT and Rail Road",
    "MeadowV": "Meadow Village",
    "Mitchel": "Mitchell",
    "NAmes": "North Ames",
    "NoRidge": "Northridge",
    "NPkVill": "Northpark Villa",
    "NridgHt": "Northridge Heights",
    "NWAmes": "Northwest Ames",
    "OldTown": "Old Town",
    "SWISU": "South & West of Iowa State University",
    "Sawyer": "Sawyer",
    "SawyerW": "Sawyer West",
    "Somerst": "Somerset",
    "StoneBr": "Stone Brook",
    "Timber": "Timberland",
    "Veenker": "Veenker",
}

OVERALL_QUAL = {
    10: "10 - Muy excelente",
    9: "9 - Excelente",
    8: "8 - Muy buena",
    7: "7 - Buena",
    6: "6 - Sobre el promedio",
    5: "5 - Promedio",
    4: "4 - Bajo el promedio",
    3: "3 - Regular",
    2: "2 - Mala",
    1: "1 - Muy mala",
}


@dataclass(frozen=True)
class Feature:
    name: str
    label: str
    section: str
    kind: str  # "select" (dropdown con leyenda) | "count" (dropdown de enteros) | "slider"
    options: dict = field(default_factory=dict)  # select: código -> etiqueta
    min_value: int = 0  # count / slider (rango de train.csv)
    max_value: int = 0  # count / slider
    help: str | None = None


GENERAL = "Ubicación y calidad general"
CONSTRUCTION = "Construcción y áreas"
ROOMS = "Habitaciones, baños y cocina"
BASEMENT = "Sótano"
GARAGE = "Garaje"

FEATURES = [
    # Ubicación y calidad general
    Feature("Neighborhood", "Vecindario", GENERAL, "select", NEIGHBORHOODS),
    Feature("OverallQual", "Calidad general de materiales y acabados", GENERAL, "select", OVERALL_QUAL),
    Feature("ExterQual", "Calidad del exterior", GENERAL, "select", {k: QUALITY[k] for k in ["Ex", "Gd", "TA", "Fa"]}),
    Feature("HeatingQC", "Calidad de la calefacción", GENERAL, "select", QUALITY),
    Feature(
        "Foundation",
        "Tipo de cimentación",
        GENERAL,
        "select",
        {
            "PConc": "Concreto vaciado",
            "CBlock": "Bloque de concreto",
            "BrkTil": "Ladrillo y teja",
            "Slab": "Losa",
            "Stone": "Piedra",
            "Wood": "Madera",
        },
    ),
    # Construcción y áreas
    Feature("YearBuilt", "Año de construcción", CONSTRUCTION, "slider", min_value=1870, max_value=2010),
    Feature(
        "YearRemodAdd",
        "Año de remodelación",
        CONSTRUCTION,
        "slider",
        min_value=1950,
        max_value=2010,
        help="Igual al año de construcción si no ha sido remodelada.",
    ),
    Feature("GrLivArea", "Área habitable sobre el suelo (pies²)", CONSTRUCTION, "slider", min_value=300, max_value=5700),
    Feature("1stFlrSF", "Área del primer piso (pies²)", CONSTRUCTION, "slider", min_value=300, max_value=4700),
    Feature("LotFrontage", "Frente del lote a la calle (pies lineales)", CONSTRUCTION, "slider", min_value=20, max_value=320),
    Feature("MasVnrArea", "Área de revestimiento de mampostería (pies²)", CONSTRUCTION, "slider", max_value=1600),
    Feature("PoolArea", "Área de piscina (pies²)", CONSTRUCTION, "slider", max_value=800, help="0 si no tiene piscina."),
    # Habitaciones, baños y cocina
    Feature(
        "TotRmsAbvGrd",
        "Total de habitaciones sobre el suelo",
        ROOMS,
        "count",
        min_value=2,
        max_value=14,
        help="No incluye baños.",
    ),
    Feature("BedroomAbvGr", "Dormitorios sobre el suelo", ROOMS, "count", max_value=8),
    Feature("FullBath", "Baños completos sobre el suelo", ROOMS, "count", max_value=3),
    Feature("HalfBath", "Medios baños sobre el suelo", ROOMS, "count", max_value=2),
    Feature("KitchenAbvGr", "Cocinas sobre el suelo", ROOMS, "count", max_value=3),
    Feature("KitchenQual", "Calidad de la cocina", ROOMS, "select", {k: QUALITY[k] for k in ["Ex", "Gd", "TA", "Fa"]}),
    Feature("Fireplaces", "Número de chimeneas", ROOMS, "count", max_value=3),
    Feature("FireplaceQu", "Calidad de la chimenea", ROOMS, "select", {**QUALITY, "NA": "Sin chimenea"}),
    # Sótano
    Feature("TotalBsmtSF", "Área total del sótano (pies²)", BASEMENT, "slider", max_value=6200, help="0 si no tiene sótano."),
    Feature(
        "BsmtQual",
        "Altura del sótano",
        BASEMENT,
        "select",
        {
            "Ex": "Excelente (100+ pulgadas)",
            "Gd": "Buena (90-99 pulgadas)",
            "TA": "Típica (80-89 pulgadas)",
            "Fa": "Regular (70-79 pulgadas)",
            "NA": "Sin sótano",
        },
    ),
    Feature(
        "BsmtFinType1",
        "Tipo de acabado del sótano",
        BASEMENT,
        "select",
        {
            "GLQ": "Habitable de buena calidad",
            "ALQ": "Habitable promedio",
            "BLQ": "Habitable bajo el promedio",
            "Rec": "Sala de recreación promedio",
            "LwQ": "Baja calidad",
            "Unf": "Sin terminar",
            "NA": "Sin sótano",
        },
    ),
    Feature("BsmtFinSF1", "Área terminada del sótano (pies²)", BASEMENT, "slider", max_value=5700),
    Feature("BsmtFullBath", "Baños completos en el sótano", BASEMENT, "count", max_value=3),
    # Garaje
    Feature(
        "GarageType",
        "Ubicación del garaje",
        GARAGE,
        "select",
        {
            "Attchd": "Adjunto a la casa",
            "Detchd": "Separado de la casa",
            "BuiltIn": "Integrado (con habitación encima)",
            "Basment": "En el sótano",
            "CarPort": "Cochera abierta (carport)",
            "2Types": "Más de un tipo",
            "NA": "Sin garaje",
        },
    ),
    Feature(
        "GarageYrBlt",
        "Año de construcción del garaje",
        GARAGE,
        "slider",
        min_value=1900,
        max_value=2010,
        help="No aplica si la vivienda no tiene garaje.",
    ),
    Feature(
        "GarageFinish",
        "Acabado interior del garaje",
        GARAGE,
        "select",
        {"Fin": "Terminado", "RFn": "Parcialmente terminado", "Unf": "Sin terminar", "NA": "Sin garaje"},
    ),
    Feature("GarageCars", "Capacidad del garaje (autos)", GARAGE, "count", max_value=4),
    Feature("GarageArea", "Área del garaje (pies²)", GARAGE, "slider", max_value=1450),
]

SECTIONS = [GENERAL, CONSTRUCTION, ROOMS, BASEMENT, GARAGE]

# Variables continuas: el valor inicial es la mediana; para el resto se usa la moda.
CONTINUOUS = {
    "GrLivArea", "GarageArea", "TotalBsmtSF", "1stFlrSF", "YearBuilt",
    "YearRemodAdd", "GarageYrBlt", "MasVnrArea", "BsmtFinSF1", "LotFrontage",
}
