"""
APLICACIÓN INTERACTIVA - ANÁLISIS DE FUGA DE EMPLEADOS
Connecta Solutions - Dashboard Ejecutivo Interactivo
Basado en Machine Learning y Análisis Predictivo
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Importar funciones de secciones
import streamlit_mejoras as sm

# Configuración de la página
st.set_page_config(
    page_title="Dashboard Fuga Empleados - Connecta Solutions",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para mejorar la visualización
st.markdown("""
<style>
    /* Variables de colores profesionales */
    :root {
        --primary-color: #2E86AB;
        --secondary-color: #A23B72;
        --accent-color: #F18F01;
        --success-color: #C73E1D;
        --bg-light: #F8F9FA;
        --text-dark: #2C3E50;
        --border-color: #E9ECEF;
    }
    
    /* Estilos generales */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header principal */
    .main-header {
        background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(46, 134, 171, 0.3);
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
    }
    
    /* Métricas */
    .metric-container {
        background: white;
        border: 1px solid var(--border-color);
        border-radius: 15px;
        padding: 2rem 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin: 0.8rem 0.4rem;
        min-height: 140px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    
    .metric-container:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(46, 134, 171, 0.25);
    }
    
    .metric-value {
        font-size: 2.8rem;
        font-weight: 800;
        margin: 0.5rem 0;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.2);
    }
    
    .metric-label {
        color: #FFFFFF !important;
        font-size: 0.9rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.4);
        background: rgba(0,0,0,0.15);
        padding: 0.4rem 1rem;
        border-radius: 20px;
        margin-top: 0.5rem;
        display: inline-block;
    }
    
    /* Colores para métricas */
    .metric-danger {
        background: linear-gradient(135deg, #DC3545 0%, #C73E1D 100%);
        border-left: 6px solid #B02A37;
        color: white;
    }
    .metric-danger .metric-value { color: #FFFFFF !important; }
    
    .metric-warning {
        background: linear-gradient(135deg, #FF6B35 0%, #F18F01 100%);
        border-left: 6px solid #E07A00;
        color: white;
    }
    .metric-warning .metric-value { color: #FFFFFF !important; }
    
    .metric-success {
        background: linear-gradient(135deg, #28A745 0%, #50B7C1 100%);
        border-left: 6px solid #218838;
        color: white;
    }
    .metric-success .metric-value { color: #FFFFFF !important; }
    
    .metric-info {
        background: linear-gradient(135deg, #007BFF 0%, #2E86AB 100%);
        border-left: 6px solid #0056B3;
        color: white;
    }
    .metric-info .metric-value { color: #FFFFFF !important; }
    
    .metric-secondary {
        background: linear-gradient(135deg, #6C757D 0%, #495057 100%);
        border-left: 6px solid #495057;
        color: white;
    }
    .metric-secondary .metric-value { color: #FFFFFF !important; }
    
    /* Alertas */
    .alert {
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid;
        margin: 1rem 0;
        background: white;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .alert-info { 
        border-left-color: var(--primary-color); 
        background: linear-gradient(135deg, rgba(46, 134, 171, 0.05) 0%, rgba(46, 134, 171, 0.02) 100%);
    }
    .alert-success { 
        border-left-color: var(--primary-color);
        background: linear-gradient(135deg, rgba(46, 134, 171, 0.05) 0%, rgba(46, 134, 171, 0.02) 100%);
    }
    .alert-warning { 
        border-left-color: var(--accent-color);
        background: linear-gradient(135deg, rgba(241, 143, 1, 0.05) 0%, rgba(241, 143, 1, 0.02) 100%);
    }
    .alert-danger { 
        border-left-color: var(--success-color);
        background: linear-gradient(135deg, rgba(199, 62, 29, 0.05) 0%, rgba(199, 62, 29, 0.02) 100%);
    }
    
    /* Selectbox y elementos */
    .stSelectbox > div > div {
        background-color: white !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        color: #2C3E50 !important;
    }
    
    .stSelectbox > div > div > div {
        color: #2C3E50 !important;
        font-weight: 600 !important;
    }
    
    .stSelectbox > div > div[data-baseweb="select"]:focus-within {
        border-color: var(--primary-color) !important;
        box-shadow: 0 0 0 2px rgba(46, 134, 171, 0.3) !important;
    }
    
    /* Dropdown options */
    div[data-baseweb="popover"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E9ECEF !important;
        border-radius: 8px !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15) !important;
    }
    
    div[data-baseweb="popover"] ul {
        background-color: #FFFFFF !important;
    }
    
    div[data-baseweb="popover"] li {
        color: #2C3E50 !important;
        background-color: #FFFFFF !important;
        font-weight: 500 !important;
    }
    
    div[data-baseweb="popover"] li:hover {
        background-color: #F8F9FA !important;
        color: var(--primary-color) !important;
        font-weight: 600 !important;
    }
    
    .stDataFrame {
        background-color: white !important;
        border-radius: 8px !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1) !important;
    }
    
    /* Headers */
    h1, h2, h3, h4 {
        color: var(--text-dark) !important;
    }
    
    h1 { 
        border-bottom: 2px solid var(--primary-color); 
        padding-bottom: 0.5rem; 
        color: #FFFFFF !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    h2 { 
        border-bottom: 1px solid var(--border-color); 
        padding-bottom: 0.3rem; 
        color: #FFFFFF !important;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.5);
    }
    h3 {
        color: #FFFFFF !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.4);
    }
    h4 {
        color: #FFFFFF !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.4);
    }
</style>
""", unsafe_allow_html=True)

# Funciones de carga de datos
@st.cache_data
def load_data():
    """Carga todos los datasets necesarios"""
    try:
        # Dataset histórico
        df_historico = pd.read_csv("./Datasets/dataset_fuga_empleados.csv")
        
        # Dataset actual
        df_actuales = pd.read_csv("./Datasets/dataset_empleados_actuales.csv")
        
        # Predicciones
        df_predicciones = pd.read_excel("./Datasets/predicciones_empleados_actuales.xlsx")
        
        return df_historico, df_actuales, df_predicciones
        
    except Exception as e:
        st.error(f"Error cargando datos: {e}")
        return None, None, None

# Funciones de métricas
def calculate_key_metrics(df_historico, df_actuales, df_predicciones):
    """Calcula métricas clave para el dashboard"""
    metrics = {}
    
    if df_historico is not None:
        # Métricas básicas
        metrics['total_historico'] = len(df_historico)
        metrics['tasa_rotacion'] = (df_historico['Attrition'].sum() / len(df_historico)) * 100
        
        # Análisis por departamento
        dept_analysis = df_historico.groupby('Departamento')['Attrition'].agg(['count', 'sum', 'mean'])
        dept_analysis['tasa'] = dept_analysis['mean'] * 100
        dept_mayor_fuga = dept_analysis['tasa'].idxmax()
        metrics['dept_mayor_fuga'] = dept_mayor_fuga
        metrics['tasa_mayor_fuga'] = dept_analysis.loc[dept_mayor_fuga, 'tasa']
        
        # Satisfacción promedio
        metrics['satisfaccion_historica'] = df_historico['Satisfaccion laboral'].mean()
        
        # Salario promedio
        metrics['salario_promedio'] = df_historico['Salario'].mean()
    
    if df_actuales is not None:
        metrics['total_actuales'] = len(df_actuales)
        if 'Satisfaccion laboral' in df_actuales.columns:
            metrics['satisfaccion_actual'] = df_actuales['Satisfaccion laboral'].mean()
    
    if df_predicciones is not None:
        # Debug: verificar columnas disponibles
        print(f"Columnas en predicciones: {df_predicciones.columns.tolist()}")
        print(f"Filas en predicciones: {len(df_predicciones)}")
        
        # Empleados en riesgo
        if 'Probabilidad' in df_predicciones.columns:
            prob_max = df_predicciones['Probabilidad'].max()
            prob_min = df_predicciones['Probabilidad'].min()
            print(f"Rango probabilidades: {prob_min:.3f} - {prob_max:.3f}")
            
            # Usar umbral más realista basado en los datos
            # Alto riesgo: >50% o empleados con Prediccion=1
            if 'Prediccion' in df_predicciones.columns:
                # Usar la predicción binaria como referencia principal
                metrics['empleados_alto_riesgo'] = (df_predicciones['Prediccion'] == 1).sum()
                metrics['empleados_riesgo_medio'] = ((df_predicciones['Probabilidad'] > 0.3) & 
                                                   (df_predicciones['Prediccion'] == 0)).sum()
            else:
                # Solo probabilidad disponible
                metrics['empleados_alto_riesgo'] = (df_predicciones['Probabilidad'] > 0.5).sum()
                metrics['empleados_riesgo_medio'] = ((df_predicciones['Probabilidad'] > 0.3) & 
                                                   (df_predicciones['Probabilidad'] <= 0.5)).sum()
            
            print(f"Empleados alto riesgo: {metrics['empleados_alto_riesgo']}")
            
        elif 'Prediccion' in df_predicciones.columns:
            pred_counts = df_predicciones['Prediccion'].value_counts()
            print(f"Conteo predicciones: {pred_counts}")
            
            metrics['empleados_alto_riesgo'] = (df_predicciones['Prediccion'] == 1).sum()
            metrics['empleados_riesgo_medio'] = 0
            
        else:
            # Buscar otras columnas que puedan indicar riesgo
            riesgo_cols = [col for col in df_predicciones.columns if any(word in col.lower() for word in ['riesgo', 'risk', 'prob', 'pred'])]
            print(f"Posibles columnas de riesgo: {riesgo_cols}")
            
            metrics['empleados_alto_riesgo'] = 0
            metrics['empleados_riesgo_medio'] = 0
    else:
        print("df_predicciones es None")
        metrics['empleados_alto_riesgo'] = 0
        metrics['empleados_riesgo_medio'] = 0
    
    # Cálculo de costos
    costo_por_empleado = 3_100_000  # COP
    empleados_perdidos_anuales = metrics.get('total_actuales', 500) * (metrics.get('tasa_rotacion', 25) / 100)
    metrics['costo_anual_estimado'] = empleados_perdidos_anuales * costo_por_empleado
    
    return metrics

# Función de navegación
def show_navigation():
    """Sistema de navegación principal"""
    st.sidebar.markdown("""
    <div style="background: linear-gradient(135deg, #2E86AB, #A23B72); padding: 1.5rem; border-radius: 10px; text-align: center; margin-bottom: 2rem;">
        <h2 style="color: white; margin: 0;">📊 Panel de Control</h2>
        <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Connecta Solutions</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Opciones de navegación
    sections = {
        "📋 Resumen Ejecutivo": "resumen",
        "📊 Análisis Situacional": "situacional",
        "🎯 Empleados en Riesgo": "riesgo",
        "📈 Visualizaciones Interactivas": "visualizaciones",
        "🤖 Modelo Predictivo": "modelo",
        "💼 Recomendaciones": "recomendaciones",
        "💰 Análisis ROI": "roi",
        "🎮 Simulador Interactivo": "simulador",
        "⚡ Análisis Tiempo Real": "tiempo_real",
        "🚨 Sistema de Alertas": "alertas",
        "📄 Generar Reporte": "reporte",
        "⚡ Dashboard Tiempo Real": "dashboard_real"
    }
    
    selected = st.sidebar.selectbox(
        "🧭 Selecciona una sección:",
        list(sections.keys()),
        key="main_navigation",
        help="Navega entre las diferentes secciones del análisis"
    )
    
    return sections[selected]

# Filtros globales
def show_filters(df_historico, df_actuales):
    """Filtros interactivos globales"""
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    <div style="background: rgba(46, 134, 171, 0.1); padding: 1rem; border-radius: 8px;">
        <h3 style="color: #2E86AB; margin: 0;">🔍 Filtros Globales</h3>
    </div>
    """, unsafe_allow_html=True)
    
    filters = {}
    
    if df_historico is not None and not df_historico.empty:
        # Filtro por departamento
        departamentos = ['Todos'] + sorted(df_historico['Departamento'].unique().tolist())
        filters['departamento'] = st.sidebar.selectbox(
            "🏢 Departamento:", 
            departamentos,
            key="filter_departamento"
        )
        
        # Filtro por rango de edad
        edad_min = int(df_historico['Edad'].min())
        edad_max = int(df_historico['Edad'].max())
        filters['edad_range'] = st.sidebar.slider(
            "👥 Rango de Edad:",
            min_value=edad_min,
            max_value=edad_max,
            value=(edad_min, edad_max),
            key="filter_edad"
        )
        
        # Filtro por satisfacción
        filters['satisfaccion_min'] = st.sidebar.slider(
            "😊 Satisfacción Mínima:",
            min_value=1,
            max_value=5,
            value=1,
            key="filter_satisfaccion"
        )
    
    return filters

def filter_data(df, filters):
    """Aplica filtros a los dataframes"""
    if df is None or df.empty:
        return df
        
    filtered_df = df.copy()
    
    # Filtro por departamento
    if filters.get('departamento') and filters['departamento'] != 'Todos':
        if 'Departamento' in filtered_df.columns:
            filtered_df = filtered_df[filtered_df['Departamento'] == filters['departamento']]
    
    # Filtro por edad
    if filters.get('edad_range'):
        if 'Edad' in filtered_df.columns:
            edad_min, edad_max = filters['edad_range']
            filtered_df = filtered_df[
                (filtered_df['Edad'] >= edad_min) & (filtered_df['Edad'] <= edad_max)
            ]
    
    # Filtro por satisfacción
    if filters.get('satisfaccion_min'):
        if 'Satisfaccion laboral' in filtered_df.columns:
            filtered_df = filtered_df[
                filtered_df['Satisfaccion laboral'] >= filters['satisfaccion_min']
            ]
    
    return filtered_df

# Función principal
def main():
    """Función principal de la aplicación"""
    # Header principal
    st.markdown("""
    <div class="main-header">
        <h1>📊 Dashboard Interactivo - Análisis de Fuga de Empleados</h1>
        <p>Connecta Solutions - Análisis Basado en Datos para RRHH</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Cargar datos
    with st.spinner('🔄 Cargando datos...'):
        df_historico, df_actuales, df_predicciones = load_data()
    
    if df_historico is None:
        st.error("❌ No se pudieron cargar los datos. Verifica que los archivos estén en la carpeta Datasets/")
        return
    
    # Navegación y filtros
    section = show_navigation()
    filters = show_filters(df_historico, df_actuales)
    
    # Aplicar filtros
    df_historico_filtered = filter_data(df_historico, filters)
    df_actuales_filtered = filter_data(df_actuales, filters)
    
    # Calcular métricas
    metrics = calculate_key_metrics(df_historico_filtered, df_actuales_filtered, df_predicciones)
    
    # Mostrar sección seleccionada
    if section == "resumen":
        sm.show_resumen_ejecutivo(metrics, df_historico_filtered, df_actuales_filtered, df_predicciones)
    elif section == "situacional":
        sm.show_analisis_situacional(metrics, df_historico_filtered, df_actuales_filtered, df_predicciones)
    elif section == "riesgo":
        sm.show_empleados_riesgo(df_predicciones, df_actuales_filtered)
    elif section == "visualizaciones":
        sm.show_visualizaciones(df_historico_filtered, df_actuales_filtered, df_predicciones)
    elif section == "modelo":
        sm.show_modelo_predictivo(df_predicciones)
    elif section == "recomendaciones":
        sm.show_recomendaciones(metrics)
    elif section == "roi":
        sm.show_analisis_roi(metrics)
    elif section == "simulador":
        sm.show_simulador_interactivo(metrics)
    elif section == "tiempo_real":
        sm.show_analisis_tiempo_real(df_predicciones)
    elif section == "alertas":
        sm.show_sistema_alertas(df_predicciones)
    elif section == "reporte":
        sm.show_generar_reporte(df_historico_filtered, df_actuales_filtered, df_predicciones, metrics)
    elif section == "dashboard_real":
        sm.show_dashboard_tiempo_real(metrics, df_predicciones)

if __name__ == "__main__":
    main()