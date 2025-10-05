# data_prep.py (versión mejorada)
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def map_attrition(series):
    """
    Normaliza múltiples representaciones de Attrition a 0/1.
    Acepta: True/False, 'si'/'no', 'verdadero'/'falso', '1'/'0', etc.
    Devuelve una Series de int (0/1).
    """
    # Guardar original para intentos posteriores
    original = series.copy()

    # Primero intentamos mapear strings normalizados
    s = series.astype(str).str.lower().str.strip()
    mapping = {
        'verdadero': 1, 'verdad': 1, 'true': 1, 't': 1, 'si': 1, 'sí': 1, '1': 1,
        'falso': 0, 'false': 0, 'f': 0, 'no': 0, '0': 0
    }
    mapped = s.map(mapping)

    # Si hay valores no mapeados, intentamos convertir directamente números/bools
    mask_na = mapped.isna()
    if mask_na.any():
        # intentar convertir a numérico (1/0)
        numeric = pd.to_numeric(original, errors='coerce')
        mapped.loc[mask_na & numeric.notna()] = numeric[mask_na & numeric.notna()].astype(int)

    # Si quedan NaN, probar booleans reales
    mask_na = mapped.isna()
    if mask_na.any():
        bool_map = original[mask_na].apply(lambda x: 1 if x is True else (0 if x is False else np.nan))
        mapped.loc[mask_na & bool_map.notna()] = bool_map[bool_map.notna()]

    # Finalmente rellenar con 0 (si aún hay valores inválidos) y convertir a int
    mapped = mapped.fillna(0).astype(int)
    return mapped

def prepare_features(df, drop_date_cols=True):
    """
    Recibe DataFrame DS1 y devuelve:
      - X (DataFrame con columnas seleccionadas)
      - y (Series binaria 0/1)
      - preprocessor (ColumnTransformer listo para fit/transform)
      - numeric_cols, categorical_cols (listas)
    Observaciones:
      - Eliminamos explícitamente 'Fecha contratacion' y 'Fecha salida' si drop_date_cols=True.
      - El preprocessor realiza imputación, escalado y one-hot encoding.
    """
    df = df.copy()

    # Opcional: eliminar fechas explícitamente
    if drop_date_cols:
        df = df.drop(columns=["Fecha contratacion", "Fecha salida"], errors=True)

    # Mapeo de la etiqueta (Attrition)
    if "Attrition" not in df.columns:
        raise ValueError("Falta columna 'Attrition' en el dataframe")
    y = map_attrition(df["Attrition"])

    # Columnas recomendadas (ajusta si tus nombres cambian)
    numeric_cols = [
        "Edad", "Meses en empresa", "Meses en area actual", "Tiempo laborado (meses)",
        "Salario", "Bono alcanzado", "Horas laboradas diarias", "Distancia casa-trabajo (Km)",
        "Satisfaccion laboral", "Ambiente laboral", "Satisfaccion con jefe", "Percepcion de crecimiento"
    ]
    categorical_cols = ["Genero", "Nivel educativo", "Estado civil", "Departamento", "Tipo de contrato"]

    # Filtramos las que realmente existan en el df
    numeric_cols = [c for c in numeric_cols if c in df.columns]
    categorical_cols = [c for c in categorical_cols if c in df.columns]

    # Guardar X con columnas seleccionadas (raw, sin transformar)
    X = df[numeric_cols + categorical_cols].copy()

    # Pipelines
    num_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    cat_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="constant", fill_value="Missing")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))

    ])

    preprocessor = ColumnTransformer([
        ("num", num_pipeline, numeric_cols),
        ("cat", cat_pipeline, categorical_cols)
    ], remainder="drop")

    return X, y, preprocessor, numeric_cols, categorical_cols

def get_feature_names(preprocessor, numeric_cols, categorical_cols):
    """
    Después de ajustar (fit) el preprocessor, llama a esta función para obtener
    la lista de nombres de columnas resultantes (numérico escalado + one-hot names).
    Ejemplo:
      preprocessor.fit(X)
      names = get_feature_names(preprocessor, numeric_cols, categorical_cols)
    """
    # nombres numéricos (se mantienen iguales)
    names = list(numeric_cols)

    # nombres one-hot
    try:
        onehot = preprocessor.named_transformers_["cat"].named_steps["onehot"]
        ohe_names = onehot.get_feature_names_out(categorical_cols)
        names.extend(list(ohe_names))
    except Exception:
        # Si no existe (p.ej. cat_pipeline no fue usado), no hacemos nada
        pass

    return names

def prepare_features_predict(df, drop_date_cols=True):
    """
    Igual que prepare_features pero para datasets sin columna Attrition (ej: ds2).
    Devuelve:
      - X (features)
      - preprocessor (sin fit aún)
      - numeric_cols, categorical_cols
    """
    df = df.copy()

    # Opcional: eliminar fechas explícitamente
    if drop_date_cols:
        df = df.drop(columns=["Fecha contratacion"], errors="ignore")

    # Columnas recomendadas
    numeric_cols = [
        "Edad", "Meses en empresa", "Meses en area actual", "Tiempo laborado (meses)",
        "Salario", "Bono alcanzado", "Horas laboradas diarias", "Distancia casa-trabajo (Km)",
        "Satisfaccion laboral", "Ambiente laboral", "Satisfaccion con jefe", "Percepcion de crecimiento"
    ]
    categorical_cols = ["Genero", "Nivel educativo", "Estado civil", "Departamento", "Tipo de contrato"]

    numeric_cols = [c for c in numeric_cols if c in df.columns]
    categorical_cols = [c for c in categorical_cols if c in df.columns]

    # Features
    X = df[numeric_cols + categorical_cols].copy()

    # Pipelines
    num_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    cat_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="constant", fill_value="Missing")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
    ])

    preprocessor = ColumnTransformer([
        ("num", num_pipeline, numeric_cols),
        ("cat", cat_pipeline, categorical_cols)
    ], remainder="drop")

    return X, preprocessor, numeric_cols, categorical_cols

