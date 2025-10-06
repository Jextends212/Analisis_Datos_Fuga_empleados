import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats
import seaborn as sns
import matplotlib.ticker as mticker
import numpy as np
from sklearn.metrics import roc_curve, auc


def info_DF(df):
    """
    Muestra la informacion del DataFrame proporcionado.
    incluyendo su forma, tipos de datos y las primeras 5 filas.
    ademas de los datos Nulos por columna.
    """
    print("Información del DataFrame:", df.info())

    print("DF shape:", df.shape)
    print("\nTipos de Datos:\n", df.dtypes)
    print("\nPrimeras 5 filas:\n", df.head())
    print("\nValores Nulos:\n", df.isnull().sum())

def clean_nulls(df):
    """
    Limpia el DataFrame eliminando registros con valores nulos.

    """
    df = df.dropna()
    df.to_excel('dataset_fuga_empleados_limpio.xlsx', index=False)

    return df

def encoding_categoricas(df):
    """
    Realiza la codificacion de las variables categoricas del DataFrame
    utilizando one-hot encoding para todas las variables categoricas
    Variables categóricas a numéricas
    (One-Hot Encoding, Label Encoding).
    """
    df = pd.get_dummies(df, columns=df.select_dtypes(include=['object']).columns, drop_first=True)
    print(df)
    return df

def statistics_ds1(df):
    """
    Calcula estadisticas descriptivas relevantes del DS1 (histrico de empleados).
    Incluye: media, mediana, moda, desviacion, min y max.

    
    """

    #Variables de interés en DS1 [Historico de empleados]
    variables_relevantes = [
        "Edad",
        "Meses en empresa",
        "Meses en area actual",
        "Tiempo laborado (meses)",
        "Salario",
        "Bono alcanzado",
        "Horas laboradas diarias",
        "Distancia casa-trabajo (Km)",
        "Satisfaccion laboral",
        "Ambiente laboral",
        "Satisfaccion con jefe",
        "Percepcion de crecimiento"
    ]

    variables = [col for col in variables_relevantes if col in df.columns]

    stats_dict = {}
    for col in variables:
        serie = df[col].dropna()

        moda_val = None
        try:
            moda_val = stats.mode(serie, keepdims=True)[0][0]
        except Exception:
            moda_val = None

        stats_dict[col] = {
            "Media": round(serie.mean(), 2),
            "Mediana": round(serie.median(), 2),
            "Moda": moda_val,
            "Desv. Estándar": round(serie.std(), 2),
            "Mínimo": round(serie.min(), 2),
            "Máximo": round(serie.max(), 2)
        }

    resumen = pd.DataFrame(stats_dict).T
    return resumen

def statistics_ds2(df):
    """
    Calcula estadísticas descriptivas relevantes del DS2 (empleados actuales).
    Incluye: media, mediana, moda, desviación estándar, mínimo y máximo.

    Args:
        df (pd.DataFrame): Dataset actual (DS2).
    
    Returns:
        pd.DataFrame: Tabla de estadísticas descriptivas.
    """

    # Variables de interés en DS2 [Empleados actuales]
    variables_relevantes = [
        "Edad",
        "Meses en empresa",
        "Meses en area actual",
        "Tiempo laborado (meses)",
        "Salario",
        "Horas laboradas diarias",
        "Distancia casa-trabajo (Km)",
        "Satisfaccion laboral",
        "Ambiente laboral",
        "Satisfaccion con jefe",
        "Percepcion de crecimiento",
        "Interés en capacitación",
        "Compromiso organizacional",
        "Nivel de estrés"
    ]

    variables = [col for col in variables_relevantes if col in df.columns]

    stats_dict = {}
    for col in variables:
        serie = df[col].dropna()

        moda_val = None
        try:
            moda_val = stats.mode(serie, keepdims=True)[0][0]
        except Exception:
            moda_val = None

        stats_dict[col] = {
            "Media": round(serie.mean(), 2),
            "Mediana": round(serie.median(), 2),
            "Moda": moda_val,
            "Desv. Estándar": round(serie.std(), 2),
            "Mínimo": round(serie.min(), 2),
            "Máximo": round(serie.max(), 2)
        }

    resumen = pd.DataFrame(stats_dict).T
    return resumen

def plot_demografia(df):
    """
    Genera graficas demograficas comparando empleados que se fueron
    vs los que permanecieron.

    """

    #Estilo de los graficos
    sns.set_theme(style="whitegrid", palette="Set2")

    #Subplots
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    #Edad vs Attrition (histograma)
    sns.histplot(data=df, x="Edad", hue="Attrition", multiple="stack", kde=True, ax=axes[0])
    axes[0].set_title("Distribucion de Edad segun Abandono")

    #Nivel educativo vs Attrition (barras)
    sns.countplot(data=df, x="Nivel educativo", hue="Attrition", ax=axes[1])
    axes[1].set_title("Nivel Educativo vs Abandono")

    #Estado civil vs Attrition (barras)
    sns.countplot(data=df, x="Estado civil", hue="Attrition", ax=axes[2])
    axes[2].set_title("Estado Civil vs Abandono")

    #espaciado
    plt.tight_layout()
    plt.show()
   
def plot_salario_attrition(df):
    """
    Genera una grafica oficial que muestra el salario promedio 
    de empleados segun Attrition (abandono o no).
    """
    """
    Muestra la distribución de salarios por Attrition
    combinando stripplot (dispersión individual) y boxplot (resumen).
    """
    fig, ax = plt.subplots(figsize=(10,6))
    
    #Boxplot para ver el resumen (mediana, IQR)
    sns.boxplot(data=df, x="Attrition", y="Salario",
                palette="Set2", width=0.3, showcaps=True, fliersize=0, ax=ax)
    
    #Stripplot encima para ver cada empleado
    sns.stripplot(data=df, x="Attrition", y="Salario",
                  jitter=True, alpha=0.5, color="black", size=4, ax=ax)
    
    #Formateamos
    formatter = mticker.FuncFormatter(lambda x, pos: f"${int(x):,}".replace(",", "."))
    ax.yaxis.set_major_formatter(formatter)
    
    ax.set_title("Distribución de Salarios según Abandono (Attrition)", fontsize=14)
    ax.set_ylabel("Salario (COP)")
    ax.set_xlabel("¿El Empleado se fue? (Attrition)")
    
    plt.show()

def plot_months_vs_attrition(df):

    '''
    Meses en empresa vs Attrition
    Boxplot para ver si los que se van tienen menos tiempo en la empresa.
    
    '''
    fig, ax = plt.subplots(figsize=(10,6))
    sns.boxplot(data=df, x="Attrition", y="Meses en empresa", ax=ax, palette="Set2")
    ax.set_title("Meses en Empresa vs Abandono (Attrition)", fontsize=14)
    ax.set_ylabel("Meses en Empresa")
    ax.set_xlabel("¿El Empleado se fue? (Attrition)")
    plt.show()

def plot_attrition_by_department(df):
    """
    Grafica el numero de empleados que se fueron (Attrition=True)
    en cada departamento con barras horizontales.
    """
    #Filtramos solo empleados que se fueron
    df_left = df[df["Attrition"] == True]

    plt.figure(figsize=(10,6))
    sns.countplot(
        data=df_left,
        y="Departamento",  
        order=df_left["Departamento"].value_counts().index,
        palette="Reds"
    )

    # Estilo
    plt.title("Número de empleados que se fueron por Departamento", fontsize=14)
    plt.xlabel("Número de empleados")
    plt.ylabel("Departamento")
    plt.tight_layout()
    plt.show()

def distance_vs_attrition_bar(df):
    """
    Grafica la distancia promedio casa-trabajo por grupo Attrition (Sí/No).
    - Agrupa por Attrition, calcula media y conteo.
    - Dibuja barras horizontales (más legible) y anota valores y N.
    """
    # --- Preprocesamiento ---
    if "Attrition" not in df.columns or "Distancia casa-trabajo (Km)" not in df.columns:
        raise ValueError("El DataFrame debe contener las columnas 'Attrition' y 'Distancia casa-trabajo (Km)'")

    #Normalizar Attrition a 'Sí' / 'No'
    s = df["Attrition"]
    if pd.api.types.is_numeric_dtype(s):
        s_norm = s.fillna(0).astype(int).map({1: "Sí", 0: "No"})
    else:
        s2 = s.astype(str).str.strip().str.lower()
        mapping = {'true': 'Sí', 'false': 'No', 'si': 'Sí', 'sí': 'Sí', 'no': 'No', '1': 'Sí', '0': 'No', 't': 'Sí', 'f': 'No'}
        s_norm = s2.map(mapping).fillna(s2)  # si no mapea, deja el string original
    df2 = df.copy()
    df2["Attr_norm"] = s_norm

    # Asegurar que Distancia sea numérica
    df2["Distancia casa-trabajo (Km)"] = pd.to_numeric(df2["Distancia casa-trabajo (Km)"], errors="coerce")

    # Agrupar y calcular media y conteo
    resumen = (df2
               .dropna(subset=["Distancia casa-trabajo (Km)"])
               .groupby("Attr_norm")["Distancia casa-trabajo (Km)"]
               .agg(["mean", "count"])
               .reset_index())

    if resumen.empty:
        raise ValueError("No hay datos válidos para 'Distancia casa-trabajo (Km)' después de limpiar.")

    # Ordenar (opcional: mostrar Sí primero)
    orden = ["Sí", "No"]
    resumen["orden"] = resumen["Attr_norm"].apply(lambda x: orden.index(x) if x in orden else 2)
    resumen = resumen.sort_values("orden").reset_index(drop=True)

    # --- Plot ---
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(8, 4))

    # Usamos seaborn con el resumen (no con el df completo)
    sns.barplot(data=resumen, y="Attr_norm", x="mean", palette=["#E76F51", "#2A9D8F"][:len(resumen)], ax=ax)

    # Etiquetas y título
    ax.set_xlabel("Distancia promedio casa-trabajo (Km)")
    ax.set_ylabel("¿El empleado se fue? (Abandono)")
    ax.set_title("Distancia promedio casa-trabajo según Abandono")

    # Anotar valores y conteos en cada barra
    max_mean = resumen["mean"].max()
    for i, row in enumerate(resumen.itertuples()):
        mean_val = row.mean
        count = int(row.count)
        ax.text(mean_val + max_mean * 0.02, i, f"{mean_val:.1f} km\nN={count}", va="center", fontsize=10)

    plt.tight_layout()
    plt.show()

def satisfaction_vs_attrition_bar(df):
    """
    Grafico de barras de satisfacción laboral segun Attrition.
    """
    plt.figure(figsize=(10,6))
    sns.countplot(data=df, x="Satisfaccion laboral", hue="Attrition", palette="Set2")
    plt.title("Distribución de Satisfacción Laboral según Abandono", fontsize=14)
    plt.xlabel("Nivel de Satisfacción Laboral")
    plt.ylabel("Número de Empleados")
    plt.legend(title="¿Se fue?")
    plt.show()

def ambiente_y_jefe_vs_attrition_counts(df):
    """
    Genera 2 graficas:
    1. Ambiente laboral vs Abandono [Conteo de empleados]
    2. Satisfacción con jefe vs Attrition (conteo de empleados)

    """

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    #1.Ambiente laboral vs Abandono

    sns.countplot(
        data=df, x="Ambiente laboral", hue="Attrition",
        palette="Set1", ax=axes[0]
    )
    axes[0].set_title("Ambiente laboral vs Abandono")
    axes[0].set_xlabel("Nivel de ambiente laboral")
    axes[0].set_ylabel("Número de empleados")
    #Ajuste de leyenda
    axes[0].legend(title="¿Se fue?", loc='upper right')


    #2.Satisfaccion con jefe vs Attrition (conteo real)
    sns.countplot(
        data=df, x="Satisfaccion con jefe", hue="Attrition",
        palette="Set1", ax=axes[1]
    )
    axes[1].set_title("Satisfacción con jefe vs Abandono (Conteo de empleados)")
    axes[1].set_xlabel("Nivel de satisfacción con jefe")
    axes[1].set_ylabel("Número de empleados")

    plt.tight_layout()
    plt.show()

def plot_growth_perception_vs_attrition(df):
    """
    Grafico de barras de percepcion de crecimiento segun Attrition.
    """
    plt.figure(figsize=(10,6))
    sns.countplot(data=df, x="Percepcion de crecimiento", hue="Attrition", palette="Set2")
    plt.title("Distribución de Percepción de Crecimiento según Abandono", fontsize=14)
    plt.xlabel("Nivel de Percepción de Crecimiento")
    plt.ylabel("Número de Empleados")
    plt.legend(title="¿Se fue?")
    plt.show()

def plot_satisfaction_by_area(df):
    """
    Grafico de barras de satisfacción laboral por area.

    """
    plt.figure(figsize=(12,6))
    sns.countplot(data=df, x="Departamento", hue="Satisfaccion laboral", palette="Set2")
    plt.title("Satisfacción Laboral por Departamento", fontsize=15)
    plt.xlabel("Departamento")
    plt.ylabel("Número de Empleados")
    plt.legend(title="Nivel de Satisfacción Laboral", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_type_of_contract_vs_attrition(df):
    """
    Tipo de contrato vs Abandono
    
    """
    plt.figure(figsize=(10,6))
    sns.countplot(data=df, x="Tipo de contrato", hue="Attrition", palette="Set2")
    plt.title("Distribución de Tipo de Contrato según Abandono", fontsize=14)
    plt.xlabel("Tipo de Contrato")
    plt.ylabel("Número de Empleados")
    plt.legend(title="¿Se fue?")
    plt.show()

def plot_by_gender_and_attrition(df):
    """
    Grafico de barras de genero vs Attrition.
    """
    plt.figure(figsize=(8,6))
    sns.countplot(data=df, x="Genero", hue="Attrition", palette="Set2")
    plt.title("Distribución de Género según Abandono", fontsize=14)
    plt.xlabel("Genero")
    plt.ylabel("Número de Empleados")
    plt.legend(title="¿Se fue?")
    plt.show()

# --- IGNORE ---

'''
****************************************************************************************
Las siguientes funciones son para el dataset generado que incluye
las predicciones del Modelo ML (DS3)

****************************************************************************************'''

def grafico_predicciones(df, col_pred="Prediccion"):
    """Distribucion de predicciones"""
    plt.figure(figsize=(6,4))
    sns.countplot(x=col_pred, data=df, palette="Set2")
    plt.title("Distribución de predicciones (0 = se queda, 1 = riesgo de salida)")
    plt.xlabel("Predicción")
    plt.ylabel("Número de empleados")
    plt.show()

def grafico_probabilidades(df, col_prob="Probabilidad"):
    """Distribución de probabilidades de salida"""
    plt.figure(figsize=(8,4))
    sns.histplot(df[col_prob], bins=20, kde=True, color="skyblue")
    plt.title("Distribución de probabilidades de salida")
    plt.xlabel("Probabilidad de salida")
    plt.ylabel("Número de empleados")
    plt.show()

def grafico_departamento(df, col_pred="Prediccion"):
    """Tasa de riesgo por departamento"""
    if "Departamento" not in df.columns:
        print("⚠️ La columna 'Departamento' no existe en el DataFrame.")
        return
    
    dept_risk = df.groupby("Departamento")[col_pred].mean().sort_values(ascending=False)
    plt.figure(figsize=(10,5))
    sns.barplot(x=dept_risk.index, y=dept_risk.values, palette="viridis")
    plt.title("Tasa de empleados en riesgo por departamento")
    plt.ylabel("Proporción en riesgo")
    plt.xticks(rotation=45)
    plt.show()

def grafico_satisfaccion(df, col_pred="Prediccion"):
    """Satisfacción laboral según predicción de salida"""
    if "Satisfaccion laboral" not in df.columns:
        print("⚠️ La columna 'Satisfaccion laboral' no existe en el DataFrame.")
        return
    
    plt.figure(figsize=(8,5))
    sns.boxplot(x=col_pred, y="Satisfaccion laboral", data=df, palette="Set3")
    plt.title("Satisfacción laboral según predicción de salida")
    plt.xlabel("Predicción (0 = se queda, 1 = riesgo)")
    plt.ylabel("Satisfacción laboral")
    plt.show()

def plot_feature_importance(model, preprocessor, num_cols=None, cat_cols=None, top_n=15):
    """
    Grafica las variables más importantes del modelo (RandomForest/XGBoost).
    - model: pipeline entrenado (puede ser ImbPipeline con steps 'preprocessor','smote','clf').
    - preprocessor: ColumnTransformer ya 'fit' (el mismo usado en entrenamiento).
    - num_cols, cat_cols: opcionales; si no se pasan, se extraen del preprocessor.
    - top_n: cuántas variables mostrar.
    
    Retorna: (feature_names, importances) (listas)
    """
    # 1) Extraer num_cols y cat_cols si no fueron pasadas
    if num_cols is None or cat_cols is None:
        num_cols = []
        cat_cols = []
        # preprocessor.transformers_ tiene tuplas (name, transformer, columns)
        for name, transformer, cols in getattr(preprocessor, "transformers_", []):
            # cols puede ser slice, lista o 'remainder' etc.
            if name == "num":
                num_cols = list(cols) if cols is not None else []
            elif name == "cat":
                cat_cols = list(cols) if cols is not None else []
        # fallback: si no encontró por nombre, intentar por orden
        if not num_cols or not cat_cols:
            # intentar usar la definición original si existe
            try:
                for name, transformer, cols in preprocessor.transformers_:
                    if hasattr(transformer, "named_steps"):
                        # heurística: pipeline con scaler -> num
                        if any(step_name in transformer.named_steps for step_name in ["scaler","imputer"]):
                            if not num_cols:
                                num_cols = list(cols)
                        # heurística: pipeline con onehot -> cat
                        if any(step_name in transformer.named_steps for step_name in ["onehot","imputer"]):
                            if not cat_cols:
                                cat_cols = list(cols)
            except Exception:
                pass

    # 2) Construir nombres de features transformadas
    feature_names = list(num_cols)  # numéricas mantienen nombre
    # Obtener nombres one-hot si aplica
    try:
        cat_pipeline = preprocessor.named_transformers_.get("cat", None)
        if cat_pipeline is not None and hasattr(cat_pipeline, "named_steps"):
            ohe = cat_pipeline.named_steps.get("onehot", None)
            if ohe is not None:
                cat_feature_names = list(ohe.get_feature_names_out(cat_cols))
                feature_names.extend(cat_feature_names)
            else:
                feature_names.extend(cat_cols)
        else:
            feature_names.extend(cat_cols)
    except Exception:
        # fallback si algo falla
        feature_names.extend(cat_cols)

    # 3) Obtener el estimador final (clf) desde el pipeline 'model'
    clf = None
    if hasattr(model, "named_steps"):
        # buscar 'clf' en named_steps, si no, tomar el último step
        if "clf" in model.named_steps:
            clf = model.named_steps["clf"]
        else:
            # último elemento
            last_name = list(model.named_steps.keys())[-1]
            clf = model.named_steps[last_name]
    else:
        clf = model

    # 4) Obtener importancias
    importances = getattr(clf, "feature_importances_", None)
    if importances is None:
        raise ValueError("El estimador no tiene atributo 'feature_importances_'. Asegúrate de usar RandomForest/XGBoost u otro que lo tenga.")

    importances = np.asarray(importances)

    # 5) Validación de longitudes: intentar recuperar nombres alternativos si hay mismatch
    if importances.shape[0] != len(feature_names):
        # Intenta obtener nombres completos del preprocessor si existe método
        try:
            # ColumnTransformer.get_feature_names_out (sklearn >=1.0)
            feature_names = list(preprocessor.get_feature_names_out())
        except Exception:
            pass

    if importances.shape[0] != len(feature_names):
        raise ValueError(
            f"Mismatch: importances tiene longitud {importances.shape[0]} pero feature_names tiene {len(feature_names)}.\n"
            "Asegúrate de pasar el preprocessor correcto (fiteado) y el mismo modelo entrenado con ese preprocessor."
        )

    # 6) Ordenar e graficar top_n
    indices = np.argsort(importances)[::-1][:top_n]
    top_feats = np.array(feature_names)[indices]
    top_imps = importances[indices]

    plt.figure(figsize=(10, max(4, 0.35 * top_n)))
    sns.barplot(x=top_imps, y=top_feats, palette="viridis")
    plt.title(f"Top {top_n} variables más influyentes")
    plt.xlabel("Importancia")
    plt.ylabel("Feature")
    plt.tight_layout()
    plt.show()

    return feature_names, importances

# --- FIN IGNORE ---


'''****************************************************************************************
Funciones para el modelo, graficas de rendimiento del modelo

*******************************************************************************************'''
def plot_roc_curve(model, X_test, y_test, model_name="Modelo"):
    """
    Genera la curva ROC y calcula el AUC para un modelo.
    """
    #Probabilidades de clase positiva
    y_prob = model.predict_proba(X_test)[:, 1]

    #Calcular puntos de la curva ROC
    fpr, tpr, thresholds = roc_curve(y_test, y_prob)
    roc_auc = auc(fpr, tpr)

    #Graficar
    plt.figure(figsize=(7, 6))
    plt.plot(fpr, tpr, color="blue", lw=2,
             label=f"{model_name} (AUC = {roc_auc:.3f})")
    plt.plot([0, 1], [0, 1], color="gray", linestyle="--")
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel("Tasa de Falsos Positivos (FPR)")
    plt.ylabel("Tasa de Verdaderos Positivos (TPR)")
    plt.title(f"Curva ROC - {model_name}")
    plt.legend(loc="lower right")
    plt.show()

