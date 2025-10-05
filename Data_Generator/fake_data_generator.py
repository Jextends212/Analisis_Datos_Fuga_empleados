import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import date, timedelta


def generar_dataset_empleados(n=1000, seed=42, output_path="dataset_fuga_empleados"):
    """
    Genera un dataset sintético de empleados con probabilidad de fuga.
    
    Args:
        n (int): Número de registros a generar (default: 1000)
        seed (int): Semilla para reproducibilidad (default: 42)
        output_path (str): Ruta base para los archivos de salida (default: "dataset_fuga_empleados")
    
    Returns:
        pd.DataFrame: Dataset generado
    """
    
    #Inicializamos Faker
    fake = Faker('es_CO')
    np.random.seed(seed)
    random.seed(seed)

    #Valores posibles de las categorías
    generos = ["Hombre", "Mujer"]
    niveles_educativos = ["Primaria", "Bachillerato", "Profesional", "Doctorado"]
    estados_civiles = ["Soltero", "Casado", "Union Libre", "Divorciado"]
    departamentos = ["Ventas", "Agente de citas", "PQRS", "Soporte al cliente"]
    tipos_contrato = ["Tiempo Indefinido", "Prestación de servicios"]

    #Rango de fechas (como date)
    fecha_inicio = date(2020, 1, 1)
    fecha_fin = date(2025, 6, 30)
    latest_start = fecha_fin - timedelta(days=30)

    data = []
    data = []
    for i in range(1, n+1):
        nombre = fake.name()
        # Generamos emails simples y consistentes
        email = (nombre.lower().replace(" ", ".").replace("á","a").replace("é","e")
                 .replace("í","i").replace("ó","o").replace("ú","u") + f".{i}@empresa.com")
        
        edad = random.randint(18, 45)  # Solo entre 18 y 45
        genero = random.choice(generos)
        nivel_educativo = random.choice(niveles_educativos)
        estado_civil = random.choice(estados_civiles)
        departamento = random.choices(departamentos, weights=[0.5, 0.2, 0.15, 0.15])[0]
        tipo_contrato = random.choice(tipos_contrato)
        
        #Fechas de contratación aleatorias (al menos 1 mes antes de fecha_fin)
        fecha_contratacion = fake.date_between(start_date=fecha_inicio, end_date=latest_start)
        #Máximo meses posibles entre contratación y fecha_fin (cap 48 meses 4 años)
        max_months_possible = min(48, int((fecha_fin - fecha_contratacion).days / 30))
        if max_months_possible < 1:
            max_months_possible = 1
        
        #Generamos atributos numéricos
        salario = round(random.uniform(1423500, 1623500), 2)
        bono = round(random.uniform(0, 200000), 2)
        horas_diarias = round(random.uniform(9, 13), 1)
        distancia = round(random.uniform(1, 10), 1)
        
        #Variables de satisfacción (1 a 5 perceptual de Likert)
        sat_lab = random.randint(1, 5)
        amb_lab = random.randint(1, 5)
        sat_jefe = random.randint(1, 5)
        percep_crec = random.randint(1, 5)
        
        # --- Probabilidad de attrition [ABANDONO] (composición) ---
        prob_attrition = 0.15  # base
        
        if departamento == "Ventas":
            prob_attrition += 0.20
        
        #Satisfacción baja suma bastante x_X
        if sat_lab <= 2:
            prob_attrition += 0.12
        if amb_lab <= 2:
            prob_attrition += 0.10
        if sat_jefe <= 2:
            prob_attrition += 0.15
        if percep_crec <= 2:
            prob_attrition += 0.07
        
        #Edad: rangos criticos 
        if 19 <= edad <= 22 or 30 <= edad <= 35:
            prob_attrition += 0.15
        
        #Efectos del salario: mientras más bajo, mayor probabilidad (normalizado)
        salario_factor = (1623500 - salario) / 200000  # 0..1
        prob_attrition += salario_factor * 0.16  # hasta +0.16
        
        #Horas y distancia
        if horas_diarias > 10:
            prob_attrition += 0.17
        elif horas_diarias > 8:
            prob_attrition += 0.15
        
        if distancia > 7:
            prob_attrition += 0.12
        elif distancia > 4:
            prob_attrition += 0.06
        
        #Limitamos las probabilidades razonables
        prob_attrition = min(prob_attrition, 0.95)
        prob_attrition = max(prob_attrition, 0.01)

        #Variable de decision: attrition
        attrition = random.random() < prob_attrition
        
        #Si se fue: elegir meses trabajados aleatorio (hasta max posible)
        if attrition:
            meses_trabajados = round(random.uniform(1, max_months_possible), 1)
            fecha_salida = fecha_contratacion + timedelta(days=int(meses_trabajados * 30))
            if fecha_salida > fecha_fin:
                fecha_salida = fecha_fin
            tiempo_laborado = round((fecha_salida - fecha_contratacion).days / 30, 1)
        else:
            #Empleado actual: meses desde contratación hasta fecha_fin
            fecha_salida = None
            tiempo_laborado = round((fecha_fin - fecha_contratacion).days / 30, 1)
            # asegurar no exceder 48
            if tiempo_laborado > 48:
                tiempo_laborado = 48.0
        
        #Meses en area actual: <= tiempo_laborado
        if tiempo_laborado >= 0.1:
            meses_area = round(random.uniform(0.1, tiempo_laborado), 1)
        else:
            meses_area = 0.1
        
        #Guardamos el registro
        data.append([
            i,
            nombre,
            email,
            edad,
            genero,
            nivel_educativo,
            estado_civil,
            departamento,
            tipo_contrato,
            round(tiempo_laborado, 1), # Meses en empresa (consistente con tiempo_laborado)
            meses_area,
            fecha_contratacion.strftime("%d-%m-%Y"),
            fecha_salida.strftime("%d-%m-%Y") if fecha_salida else None,
            tiempo_laborado if attrition else None,  # Tiempo laborado solo si salió
            salario,
            bono,
            horas_diarias,
            distancia,
            sat_lab,
            amb_lab,
            sat_jefe,
            percep_crec,
            attrition
        ])

    #Columnas
    columns = [
        "ID", "Nombre completo", "Email", "Edad", "Genero", "Nivel educativo",
        "Estado civil", "Departamento", "Tipo de contrato", "Meses en empresa",
        "Meses en area actual", "Fecha contratacion", "Fecha salida",
        "Tiempo laborado (meses)", "Salario", "Bono alcanzado",
        "Horas laboradas diarias", "Distancia casa-trabajo (Km)",
        "Satisfaccion laboral", "Ambiente laboral", "Satisfaccion con jefe",
        "Percepcion de crecimiento", "Attrition"
    ]

    df = pd.DataFrame(data, columns=columns)

    # Exportamos a CSV y Excel 
    csv_path = f"{output_path}.csv"
    xlsx_path = f"{output_path}.xlsx"
    
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
   
    df.to_excel(xlsx_path, index=False)

    print(f"✅ Dataset generado con éxito: {csv_path} / {xlsx_path}")
    
    return df

def generar_dataset_empleados_actuales(n=100, seed=42, output_path="dataset_empleados_actuales"):
    """
    Genera un dataset sintético de empleados actuales (DS2) para análisis predictivo de fuga.
    
    Args:
        n (int): Número de registros a generar (default: 100)
        seed (int): Semilla para reproducibilidad
        output_path (str): Ruta base para guardar el CSV y XLSX
    
    Returns:
        pd.DataFrame: Dataset generado
    """
    fake = Faker('es_CO')
    np.random.seed(seed)
    random.seed(seed)

    generos = ["Hombre", "Mujer"]
    niveles_educativos = ["Primaria", "Bachillerato", "Profesional", "Doctorado"]
    estados_civiles = ["Soltero", "Casado", "Union Libre", "Divorciado"]
    departamentos = ["Ventas", "Agente de citas", "PQRS", "Soporte al cliente"]
    tipos_contrato = ["Tiempo Indefinido", "Prestación de servicios"]

    fecha_inicio = date(2020, 1, 1)
    fecha_fin = date(2025, 6, 30)
    latest_start = fecha_fin - timedelta(days=30)

    data = []
    for i in range(1, n+1):
        nombre = fake.name()
        email = (nombre.lower().replace(" ", ".").replace("á","a")
                 .replace("é","e").replace("í","i").replace("ó","o")
                 .replace("ú","u") + f".{i}@empresa.com")

        edad = random.randint(18, 45)
        genero = random.choice(generos)
        nivel_educativo = random.choice(niveles_educativos)
        estado_civil = random.choice(estados_civiles)
        departamento = random.choices(departamentos, weights=[0.5, 0.2, 0.15, 0.15])[0]
        tipo_contrato = random.choice(tipos_contrato)

        fecha_contratacion = fake.date_between(start_date=fecha_inicio, end_date=latest_start)

        tiempo_laborado = round((fecha_fin - fecha_contratacion).days / 30, 1)
        if tiempo_laborado > 48:
            tiempo_laborado = 48.0

        meses_area = round(random.uniform(0.1, tiempo_laborado), 1)

        salario = round(random.uniform(1423500, 1623500), 2)
        bono = round(random.uniform(0, 200000), 2)
        horas_diarias = round(random.uniform(6, 14), 1)
        distancia = round(random.uniform(1, 10), 1)

        sat_lab = random.randint(1, 5)
        amb_lab = random.randint(1, 5)
        sat_jefe = random.randint(1, 5)
        percep_crec = random.randint(1, 5)

        # Nuevas variables
        ausentismo = random.randint(0, 15)  # días de ausencia en el último año
        calif_desempeno = round(random.uniform(1.0, 5.0), 2)  # escala 1.0 - 5.0

        data.append([
            i, nombre, email, edad, genero, nivel_educativo, estado_civil,
            departamento, tipo_contrato, tiempo_laborado, meses_area,
            fecha_contratacion.strftime("%d-%m-%Y"),
            salario, bono, horas_diarias, distancia,
            sat_lab, amb_lab, sat_jefe, percep_crec,
            ausentismo, calif_desempeno
        ])

    columns = [
        "ID", "Nombre completo", "Email", "Edad", "Genero", "Nivel educativo",
        "Estado civil", "Departamento", "Tipo de contrato",
        "Meses en empresa", "Meses en area actual", "Fecha contratacion",
        "Salario", "Bono alcanzado", "Horas laboradas diarias", "Distancia casa-trabajo (Km)",
        "Satisfaccion laboral", "Ambiente laboral", "Satisfaccion con jefe",
        "Percepcion de crecimiento", "Ausentismo (dias)", "Calificacion desempeño"
    ]

    df = pd.DataFrame(data, columns=columns)

    csv_path = f"{output_path}.csv"
    xlsx_path = f"{output_path}.xlsx"

    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    df.to_excel(xlsx_path, index=False)

    print(f"✅ Dataset DS2 generado con éxito: {csv_path} / {xlsx_path}")
    return df


if __name__ == "__main__":

    '''dataset = generar_dataset_empleados()
    print(f"📊 Dataset generado con {len(dataset)} registros")


    dataset_actual  = generar_dataset_empleados_actuales()
    print(f"📊 Dataset DS2 generado con {len(dataset_actual)} registros")

'''

