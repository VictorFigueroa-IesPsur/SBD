import pprint
from pymongo import MongoClient, ASCENDING, DESCENDING

# Conexión a MongoDB en Docker (mismo nombre de BD que en el proyecto EduSuccess)
client = MongoClient("mongodb://localhost:27017/")
db = client["edusuccess_db"]
coleccion = db["expedientes_alumnos"]


def mostrar_registros(registros, titulo="RESULTADOS"):
    """Muestra por consola todos los documentos usando únicamente librería estándar."""
    print(f"\n--- {titulo} ---")
    lista = list(registros) if not isinstance(registros, list) else registros
    if not lista:
        print("No se encontraron registros.")
        return
    for doc in lista:
        pprint.pprint(doc)
        print("-" * 50)
    print(f"Total registros mostrados: {len(lista)}\n")


def cargar_datos_iniciales():
    """Carga 12 expedientes de EduSuccess preparados para probar las 20 operaciones."""
    coleccion.drop()
    datos = [
        {
            "dni": "12345678A",
            "nombre": "Juanita Pino Castañeda",
            "ciclo": "ASIR",
            "turno": "Mañana",
            "nota_media": 5.4,
            "score_abandono": 0.78,
            "nivel_riesgo": "Alto",
            "faltas_injustificadas": 12,
            "factor_principal": "Absentismo reiterado a primera hora",
            "modulos": ["Sistemas Informaticos", "Redes Locales", "Bases de Datos"],
            "plan_intervencion": "Tutoría individual semanal",
        },
        {
            "dni": "23456789B",
            "nombre": "Vinicio Alemán Machado",
            "ciclo": "DAM",
            "turno": "Tarde",
            "nota_media": 6.2,
            "score_abandono": 0.55,
            "nivel_riesgo": "Medio",
            "faltas_injustificadas": 6,
            "factor_principal": "Baja participación en LMS",
            "modulos": ["Modelos de Big Data", "Programacion", "Bases de Datos"],
            "plan_intervencion": "Seguimiento por orientador",
        },
        {
            "dni": "34567890C",
            "nombre": "Lucía Morales Vega",
            "ciclo": "ASIR",
            "turno": "Mañana",
            "nota_media": 8.9,
            "score_abandono": 0.12,
            "nivel_riesgo": "Bajo",
            "faltas_injustificadas": 0,
            "factor_principal": None,
            "modulos": ["Sistemas Informaticos", "Servicios de Red", "Seguridad"],
        },
        {
            "dni": "45678901D",
            "nombre": "Carlos Mendoza Ruiz",
            "ciclo": "DAW",
            "turno": "Tarde",
            "nota_media": 4.1,
            "score_abandono": 0.89,
            "nivel_riesgo": "Alto",
            "faltas_injustificadas": 18,
            "factor_principal": "Suspensos múltiples en 1er trimestre",
            "modulos": ["Desarrollo Web Cliente", "Bases de Datos", "Despliegue"],
            "plan_intervencion": "Refuerzo psicopedagógico urgente",
        },
        {
            "dni": "56789012E",
            "nombre": "Elena Navarro Ortiz",
            "ciclo": "DAM",
            "turno": "Mañana",
            "nota_media": 9.2,
            "score_abandono": 0.08,
            "nivel_riesgo": "Bajo",
            "faltas_injustificadas": 1,
            "factor_principal": None,
            "modulos": ["Modelos de Big Data", "Acceso a Datos", "Programacion"],
        },
        {
            "dni": "67890123F",
            "nombre": "Javier Domínguez Soto",
            "ciclo": "SMR",
            "turno": "Mañana",
            "nota_media": 5.8,
            "score_abandono": 0.48,
            "nivel_riesgo": "Medio",
            "faltas_injustificadas": 4,
            "factor_principal": "Retrasos frecuentes en torno de acceso",
            "modulos": ["Montaje de Equipos", "Sistemas Operativos", "Redes Locales"],
        },
        {
            "dni": "78901234G",
            "nombre": "Sofía Herrera Blanco",
            "ciclo": "ASIR",
            "turno": "Tarde",
            "nota_media": 7.5,
            "score_abandono": 0.21,
            "nivel_riesgo": "Bajo",
            "faltas_injustificadas": 2,
            "factor_principal": None,
            "modulos": ["Sistemas Informaticos", "Bases de Datos", "Cloud Computing"],
        },
        {
            "dni": "89012345H",
            "nombre": "Diego Castro Romero",
            "ciclo": "DAW",
            "turno": "Mañana",
            "nota_media": 3.8,
            "score_abandono": 0.92,
            "nivel_riesgo": "Alto",
            "faltas_injustificadas": 21,
            "factor_principal": "Desconexión prolongada de plataforma",
            "modulos": ["Desarrollo Web Servidor", "Bases de Datos", "Interfaces"],
            "plan_intervencion": "Contacto familiar y apoyo docente",
        },
        {
            "dni": "90123456J",
            "nombre": "Paula Iglesias Gil",
            "ciclo": "DAM",
            "turno": "Tarde",
            "nota_media": 8.1,
            "score_abandono": 0.15,
            "nivel_riesgo": "Bajo",
            "faltas_injustificadas": 0,
            "factor_principal": None,
            "modulos": ["Modelos de Big Data", "Programacion", "Sistemas de Gestion"],
        },
        {
            "dni": "11223344K",
            "nombre": "Marcos Jiménez León",
            "ciclo": "SMR",
            "turno": "Tarde",
            "nota_media": 4.9,
            "score_abandono": 0.67,
            "nivel_riesgo": "Medio",
            "faltas_injustificadas": 9,
            "factor_principal": "Faltas en módulos prácticos",
            "modulos": ["Aplicaciones Web", "Seguridad Informatica", "Redes Locales"],
            "plan_intervencion": "Desdoble de prácticas",
        },
        {
            "dni": "22334455L",
            "nombre": "Andrea Vázquez Peña",
            "ciclo": "ASIR",
            "turno": "Mañana",
            "nota_media": 6.8,
            "score_abandono": 0.30,
            "nivel_riesgo": "Bajo",
            "faltas_injustificadas": 3,
            "factor_principal": None,
            "modulos": ["Sistemas Informaticos", "Administracion de SO", "Bases de Datos"],
        },
        {
            "dni": "33445566M",
            "nombre": "Hugo Serrano Cruz",
            "ciclo": "DAW",
            "turno": "Mañana",
            "nota_media": 5.1,
            "score_abandono": 0.74,
            "nivel_riesgo": "Alto",
            "faltas_injustificadas": 15,
            "factor_principal": "Pérdida de evaluación continua",
            "modulos": ["Desarrollo Web Cliente", "Desarrollo Web Servidor", "Bases de Datos"],
            "plan_intervencion": "Plan de recuperación individual",
        },
    ]
    res = coleccion.insert_many(datos)
    insertados = list(coleccion.find({"_id": {"$in": res.inserted_ids}}))
    mostrar_registros(insertados, "0. EXPEDIENTES INICIALES DE EDUSUCCESS CARGADOS (12 REGISTROS)")


# 1 - Insertar un registro en una Colección
def op_1_insertar_uno():
    dni = input("DNI del alumno: ").strip()
    nombre = input("Nombre completo: ").strip()
    ciclo = input("Ciclo formativo (ASIR, DAM, DAW, SMR): ").strip()
    turno = input("Turno (Mañana / Tarde): ").strip()
    nota_media = float(input("Nota media (0-10): "))
    score_abandono = float(input("Score de abandono (0.00 - 1.00): "))
    nivel_riesgo = input("Nivel de riesgo (Bajo / Medio / Alto): ").strip()
    faltas = int(input("Faltas injustificadas: "))
    factor = input("Factor principal de riesgo (dejar vacío para nulo/None): ").strip()
    modulos = [m.strip() for m in input("Módulos matriculados separados por coma: ").split(",")]

    nuevo_doc = {
        "dni": dni,
        "nombre": nombre,
        "ciclo": ciclo,
        "turno": turno,
        "nota_media": nota_media,
        "score_abandono": score_abandono,
        "nivel_riesgo": nivel_riesgo,
        "faltas_injustificadas": faltas,
        "factor_principal": factor if factor else None,
        "modulos": modulos,
    }
    res = coleccion.insert_one(nuevo_doc)
    creado = coleccion.find_one({"_id": res.inserted_id})
    mostrar_registros([creado], "1. EXPEDIENTE INSERTADO")


# 2 - Insertar varios registros en una Colección
def op_2_insertar_varios():
    cantidad = int(input("¿Cuántos expedientes deseas insertar?: "))
    nuevos = []
    for i in range(cantidad):
        print(f"\nAlumno #{i + 1}:")
        dni = input("  DNI: ").strip()
        nombre = input("  Nombre completo: ").strip()
        ciclo = input("  Ciclo (ASIR, DAM, DAW, SMR): ").strip()
        turno = input("  Turno (Mañana / Tarde): ").strip()
        nota_media = float(input("  Nota media: "))
        score_abandono = float(input("  Score abandono (0.0 - 1.0): "))
        nivel_riesgo = input("  Nivel riesgo (Bajo / Medio / Alto): ").strip()
        faltas = int(input("  Faltas injustificadas: "))
        modulos = [m.strip() for m in input("  Módulos (separados por coma): ").split(",")]
        nuevos.append({
            "dni": dni,
            "nombre": nombre,
            "ciclo": ciclo,
            "turno": turno,
            "nota_media": nota_media,
            "score_abandono": score_abandono,
            "nivel_riesgo": nivel_riesgo,
            "faltas_injustificadas": faltas,
            "factor_principal": None,
            "modulos": modulos,
        })
    res = coleccion.insert_many(nuevos)
    creados = list(coleccion.find({"_id": {"$in": res.inserted_ids}}))
    mostrar_registros(creados, "2. EXPEDIENTES INSERTADOS")


# 3 - Actualizar un registro de una Colección
def op_3_actualizar_uno():
    dni = input("DNI exacto del alumno a actualizar (ej. 12345678A): ").strip()
    nuevo_score = float(input("Nuevo score de abandono (ej. 0.45): "))
    nuevo_riesgo = input("Nuevo nivel de riesgo (Bajo / Medio / Alto): ").strip()
    filtro = {"dni": dni}
    coleccion.update_one(
        filtro,
        {"$set": {"score_abandono": nuevo_score, "nivel_riesgo": nuevo_riesgo}},
    )
    actualizado = coleccion.find_one(filtro)
    mostrar_registros([actualizado] if actualizado else [], "3. EXPEDIENTE ACTUALIZADO")


# 4 - Actualizar varios registros en una Colección
def op_4_actualizar_varios():
    ciclo = input("Ciclo formativo a actualizar (ej. ASIR): ").strip()
    nuevo_plan = input("Plan de intervención a asignar a todo ese ciclo: ").strip()
    filtro = {"ciclo": ciclo}
    ids_afectados = [doc["_id"] for doc in coleccion.find(filtro, {"_id": 1})]
    coleccion.update_many(filtro, {"$set": {"plan_intervencion": nuevo_plan}})
    actualizados = list(coleccion.find({"_id": {"$in": ids_afectados}}))
    mostrar_registros(actualizados, f"4. EXPEDIENTES ACTUALIZADOS (ciclo = {ciclo})")


# 5 - Obtener varios registros por un filtro de un atributo
def op_5_filtrar_un_atributo():
    nivel = input("Filtrar por nivel de riesgo (Bajo / Medio / Alto): ").strip()
    resultados = coleccion.find({"nivel_riesgo": nivel})
    mostrar_registros(resultados, f"5. FILTRO POR UN ATRIBUTO (nivel_riesgo = {nivel})")


# 6 - Obtener varios registros por un filtro por varios atributos
def op_6_filtrar_varios_atributos():
    ciclo = input("Ciclo formativo (ej. ASIR): ").strip()
    turno = input("Turno (Mañana / Tarde): ").strip()
    resultados = coleccion.find({"ciclo": ciclo, "turno": turno})
    mostrar_registros(resultados, f"6. FILTRO POR VARIOS ATRIBUTOS (ciclo={ciclo}, turno={turno})")


# 7 - Obtener registros que NO tengan valores nulos en un atributo
def op_7_no_nulos():
    resultados = coleccion.find({"factor_principal": {"$ne": None}})
    mostrar_registros(resultados, "7. ALUMNOS CON 'factor_principal' NO NULO (CON CAUSA DE RIESGO)")


# 8 - Obtener registros que NO tengan un atributo en concreto
def op_8_sin_atributo():
    resultados = coleccion.find({"plan_intervencion": {"$exists": False}})
    mostrar_registros(resultados, "8. ALUMNOS SIN EL ATRIBUTO 'plan_intervencion'")


# 9 - Obtener registros que tengan un valor que coincida con una lista ($in)
def op_9_coincide_lista():
    entrada = input("Introduce ciclos separados por coma (ej. ASIR, DAM): ")
    lista_ciclos = [c.strip() for c in entrada.split(",")]
    resultados = coleccion.find({"ciclo": {"$in": lista_ciclos}})
    mostrar_registros(resultados, f"9. COINCIDENCIA CON LISTA ($in): {lista_ciclos}")


# 10 - Obtener registros con atributo numérico superior al especificado ($gt)
def op_10_numerico_superior():
    umbral = float(input("Mostrar alumnos con score_abandono superior a (ej. 0.60): "))
    resultados = coleccion.find({"score_abandono": {"$gt": umbral}})
    mostrar_registros(resultados, f"10. SCORE ABANDONO SUPERIOR A {umbral} ($gt)")


# 11 - Obtener registros que cumplan una condición u otra ($or)
def op_11_condicion_or():
    faltas_min = int(input("Condición 1 -> Faltas injustificadas >= (ej. 15): "))
    nota_max = float(input("Condición 2 -> O nota media < (ej. 5.0): "))
    resultados = coleccion.find({
        "$or": [
            {"faltas_injustificadas": {"$gte": faltas_min}},
            {"nota_media": {"$lt": nota_max}},
        ]
    })
    mostrar_registros(resultados, "11. ALERTA TEMPRANA CON CONDICIÓN OR ($or)")


# 12 - Obtener registros que NO cumplan una condición en concreto ($not)
def op_12_no_cumplan_condicion():
    riesgo_excluido = input("Excluir alumnos con nivel de riesgo (ej. Bajo): ").strip()
    resultados = coleccion.find({"nivel_riesgo": {"$not": {"$eq": riesgo_excluido}}})
    mostrar_registros(resultados, f"12. NO CUMPLEN CONDICIÓN ($not nivel_riesgo == {riesgo_excluido})")


# 13 - Eliminar un registro de una Colección
def op_13_eliminar_uno():
    dni = input("DNI exacto del expediente a eliminar: ").strip()
    filtro = {"dni": dni}
    a_eliminar = coleccion.find_one(filtro)
    if a_eliminar:
        coleccion.delete_one({"_id": a_eliminar["_id"]})
        mostrar_registros([a_eliminar], "13. EXPEDIENTE ELIMINADO")
    else:
        print("\nNo se encontró ningún alumno con ese DNI.\n")


# 14 - Eliminar varios registros de una Colección
def op_14_eliminar_varios():
    ciclo = input("Eliminar todos los expedientes del ciclo (ej. SMR): ").strip()
    filtro = {"ciclo": ciclo}
    a_eliminar = list(coleccion.find(filtro))
    if a_eliminar:
        coleccion.delete_many(filtro)
        mostrar_registros(a_eliminar, f"14. EXPEDIENTES ELIMINADOS (ciclo = {ciclo})")
    else:
        print("\nNo se encontraron expedientes para eliminar.\n")


# 15 - Búsqueda ordenada de forma ascendente
def op_15_orden_ascendente():
    resultados = coleccion.find().sort("nota_media", ASCENDING)
    mostrar_registros(resultados, "15. ORDENADO ASCENDENTE POR NOTA MEDIA (MENOR A MAYOR)")


# 16 - Búsqueda ordenada de forma descendente
def op_16_orden_descendente():
    resultados = coleccion.find().sort("score_abandono", DESCENDING)
    mostrar_registros(resultados, "16. ORDENADO DESCENDENTE POR SCORE DE ABANDONO (MAYOR RIESGO PRIMERO)")


# 17 - Búsqueda limitada por 10 registros
def op_17_limite_10():
    resultados = coleccion.find().limit(10)
    mostrar_registros(resultados, "17. BÚSQUEDA LIMITADA A 10 EXPEDIENTES")


# 18 - Filtrar por expresión regular ($regex)
def op_18_regex():
    patron = input("Patrón regex para buscar en nombre del alumno (ej. ^Juan|Morales): ").strip()
    resultados = coleccion.find({"nombre": {"$regex": patron, "$options": "i"}})
    mostrar_registros(resultados, f"18. FILTRO POR EXPRESIÓN REGULAR ($regex: {patron})")


# 19 - Filtrar con operación de tipo Array ($all)
def op_19_operacion_array():
    entrada = input("Módulos que debe cursar simultáneamente (ej. Sistemas Informaticos, Bases de Datos): ")
    modulos = [m.strip() for m in entrada.split(",")]
    resultados = coleccion.find({"modulos": {"$all": modulos}})
    mostrar_registros(resultados, f"19. OPERACIÓN ARRAY ($all en modulos): {modulos}")


# 20 - Filtrar con operación de tipo Evaluation que no sea regex ($mod)
def op_20_operacion_evaluation():
    divisor = int(input("Mostrar alumnos cuyas faltas injustificadas sean múltiplo de (ej. 3): "))
    resultados = coleccion.find({"faltas_injustificadas": {"$mod": [divisor, 0]}})
    mostrar_registros(resultados, f"20. OPERACIÓN EVALUATION ($mod: faltas divisibles por {divisor})")


def menu():
    # Variables para indicar cuantos expedientes hay guardados
    contar = (coleccion.find())
    total = list(contar)
    totalnum= len(total)
    opciones = {
    #Opciones del menu
        "0": (f"Cargar datos iniciales EduSuccess ({totalnum} expedientes)", cargar_datos_iniciales),
        "1": ("Insertar un registro", op_1_insertar_uno),
        "2": ("Insertar varios registros", op_2_insertar_varios),
        "3": ("Actualizar un registro", op_3_actualizar_uno),
        "4": ("Actualizar varios registros", op_4_actualizar_varios),
        "5": ("Obtener registros por filtro de un atributo", op_5_filtrar_un_atributo),
        "6": ("Obtener registros por filtro de varios atributos", op_6_filtrar_varios_atributos),
        "7": ("Obtener registros sin valores nulos en un atributo", op_7_no_nulos),
        "8": ("Obtener registros que no tengan un atributo concreto", op_8_sin_atributo),
        "9": ("Obtener registros que coincidan con lista de valores ($in)", op_9_coincide_lista),
        "10": ("Obtener registros con atributo numérico superior ($gt)", op_10_numerico_superior),
        "11": ("Obtener registros que cumplan una condición u otra ($or)", op_11_condicion_or),
        "12": ("Obtener registros que NO cumplan una condición ($not)", op_12_no_cumplan_condicion),
        "13": ("Eliminar un registro", op_13_eliminar_uno),
        "14": ("Eliminar varios registros", op_14_eliminar_varios),
        "15": ("Búsqueda ordenada ascendente", op_15_orden_ascendente),
        "16": ("Búsqueda ordenada descendente", op_16_orden_descendente),
        "17": ("Búsqueda limitada a 10 registros", op_17_limite_10),
        "18": ("Filtrar por expresión regular ($regex)", op_18_regex),
        "19": ("Filtrar con operación de tipo Array ($all)", op_19_operacion_array),
        "20": ("Filtrar con operación de tipo Evaluation no regex ($mod)", op_20_operacion_evaluation),
    }

    while True:
        print("=" * 65)
        print("      EDUSUCCESS - ANALÍTICA DE RIESGO ESCOLAR (MONGODB)")
        print("=" * 65)
        for clave, (descripcion, _) in opciones.items():
            print(f"  {clave:>2} - {descripcion}")
        print("  99 - Salir")
        print("=" * 65)

        eleccion = input("Selecciona una operación: ").strip()
        if eleccion == "99":
            print("Cerrando EduSuccess MongoDB...")
            break
        elif eleccion in opciones:
            try:
                opciones[eleccion][1]()
            except ValueError:
                print("\n[Error] Formato numérico no válido.\n")
        else:
            print("\n[Error] Opción no válida.\n")


if __name__ == "__main__":
    menu()