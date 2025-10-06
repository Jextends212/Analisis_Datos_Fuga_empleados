# 📊 Aplicación Interactiva - Análisis de Fuga de Empleados

## 🚀 Descripción

Esta aplicación web interactiva proporciona un análisis completo y en tiempo real de la fuga de empleados en Contact Centers, incluyendo predicciones de Machine Learning y recomendaciones estratégicas.

## ✨ Características Principales

### 📋 **Secciones Disponibles: MENU DESPLEGABLE con emojis**

1. **📋 Resumen Ejecutivo**
   - Visión general del problema de negocio
   - Objetivos del proyecto
   - Métricas principales

2. **📊 Análisis Situacional**
   - KPIs dinámicos con filtros interactivos
   - Métricas por departamento
   - Análisis de empleados en riesgo

3. **📈 Visualizaciones**
   - Gráficos interactivos con Plotly
   - Filtros por departamento, edad y nivel de riesgo
   - Dashboard ejecutivo

4. **🤖 Modelo Predictivo**
   - Métricas de rendimiento del modelo
   - Importancia de variables
   - Matriz de confusión

5. **🎯 Empleados en Riesgo**
   - Lista detallada de empleados en riesgo crítico
   - Segmentación por nivel de riesgo
   - Perfil de empleados en riesgo

6. **💼 Recomendaciones**
   - Plan de acción priorizado
   - Estrategias de retención
   - Cronograma de implementación

7. **💰 ROI y Costos**
   - Análisis de retorno de inversión
   - Simulador de escenarios
   - Comparación de costos

8. **🎮 Simulador Interactivo** ⭐ NUEVO
   - Simula el impacto de diferentes intervenciones
   - Sliders para ajustar parámetros
   - Visualización de escenarios en tiempo real

9. **⚡ Análisis Tiempo Real** ⭐ NUEVO
   - Análisis dinámico de empleados en riesgo
   - Umbral de riesgo configurable
   - Top empleados en mayor riesgo

10. **🚨 Sistema de Alertas** ⭐ NUEVO
    - Alertas automáticas por niveles de riesgo
    - Configuración de umbrales
    - Simulación de notificaciones por email

11. **📄 Generar Reporte** ⭐ NUEVO
    - Exportación a Excel/CSV
    - Reporte personalizable
    - Descarga directa desde la aplicación

12. **⚡ Dashboard Tiempo Real** ⭐ NUEVO
    - Métricas en tiempo real simuladas
    - Actividad por horas
    - Auto-actualización opcional

## 🔧 Funcionalidades Interactivas

### 🔍 **Filtros Dinámicos:**
- **Por Departamento:** Filtra análisis por área específica
- **Por Nivel de Riesgo:** Segmenta empleados según probabilidad de fuga
- **Por Rango de Edad:** Analiza patrones demográficos

### 📊 **Visualizaciones Interactivas:**
- Gráficos de barras dinámicos con Plotly
- Métricas con deltas y comparaciones
- Tablas interactivas con ordenamiento
- Histogramas de distribución de riesgo

### ⚙️ **Simuladores:**
- **Simulador de Escenarios:** Ajusta parámetros de intervención
- **Configurador de ROI:** Modifica costos y proyecciones
- **Sistema de Alertas:** Personaliza umbrales de notificación

## 📥 **Exportación de Datos:**
- Reportes en formato Excel con múltiples hojas
- Exportación CSV para análisis adicional
- Listas de empleados en riesgo para acción inmediata

## 🎯 **Para Gerencia:**

### **Métricas Clave Siempre Visibles:**
- Tasa de rotación histórica
- Número de empleados actuales
- Empleados en riesgo alto
- ROI proyectado de intervenciones

### **Insights Accionables:**
- Identificación de empleados críticos
- Recomendaciones priorizadas por impacto/costo
- Cronograma de implementación claro
- Proyecciones financieras detalladas

## 🚀 **Cómo Usar la Aplicación:**

1. **Navegación:** Use el menú lateral para seleccionar secciones
2. **Filtros:** Configure filtros en la barra lateral para análisis específicos
3. **Interacción:** Haga clic en gráficos para detalles adicionales
4. **Exportación:** Use "Generar Reporte" para descargar análisis
5. **Alertas:** Configure umbrales en "Sistema de Alertas"
6. **Simulación:** Experimente con diferentes escenarios

## 🔧 **Instalación y Ejecución:**

```bash
# 1. Activar entorno virtual
.\.venv\Scripts\activate

# 2. Instalar dependencias (si es necesario)
pip install streamlit plotly pandas numpy openpyxl

# 3. Ejecutar aplicación
streamlit run informe_interactivo.py

# 4. Abrir en navegador
# La aplicación se abrirá automáticamente en http://localhost:8501
```

## 📁 **Estructura de Archivos:**

```
📦 Proyecto
├── 📄 informe_interactivo.py          # Aplicación principal
├── 📄 streamlit_mejoras.py            # Funciones interactivas
├── 📄 funciones_adicionales.py        # Exportación y alertas
├── 📄 requirements.txt                # Dependencias
├── 📂 Datasets/                       # Datos del proyecto
│   ├── dataset_fuga_empleados.csv
│   ├── dataset_empleados_actuales.csv
│   └── predicciones_empleados_actuales.xlsx
└── 📄 best_model.joblib               # Modelo entrenado
```

## 🎨 **Personalización:**

La aplicación es completamente personalizable:
- **Colores y tema:** Modificar CSS en el archivo principal
- **Métricas:** Agregar nuevas métricas en las funciones
- **Filtros:** Añadir filtros adicionales según necesidades
- **Exportación:** Personalizar formato de reportes

## 📈 **Beneficios para el Negocio:**

- **Decisiones Basadas en Datos:** Análisis cuantitativo de factores de fuga
- **Intervención Proactiva:** Identificación temprana de empleados en riesgo
- **ROI Medible:** Justificación clara de inversiones en retención
- **Monitoreo Continuo:** Seguimiento en tiempo real de indicadores clave

## 🔮 **Próximas Mejoras:**

- Integración con sistemas de RRHH
- Notificaciones automáticas por email/SMS
- Predicciones en tiempo real
- Dashboard móvil optimizado
- Integración con herramientas de BI empresariales

---

**Desarrollado para:** Gerencia General y Recursos Humanos de Connecta Solutions 
**Fecha:** Octubre 2025  
**Versión:** 2.0 (Interactiva)  

*Esta aplicación transforma el análisis de fuga de empleados en una experiencia interactiva y accionable para la toma de decisiones estratégicas.*

Ejecutar la app con el comando:
cd "C:\Users\admin\Desktop\Analisis Datos 5" && .\.venv\Scripts\Activate.ps1 && streamlit run informe_interactivo.py --server.port 8513