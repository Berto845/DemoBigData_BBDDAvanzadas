#!/usr/bin/env python3
"""
GanaderIA.py
"""
import os
import time
from typing import Optional
from pymongo import MongoClient
import pandas as pd


def conectar_mongodb():
    """Conecta a MongoDB usando variables de entorno (como hacías con MySQL) o local por defecto.

    Variables de entorno opcionales:
    - MONGO_URI: URI de conexión (por defecto 'mongodb://localhost:27017/').
    - DB_NAME: nombre de la base de datos (por defecto 'yahoo_answers').

    Devuelve la instancia `Database` si la conexión tiene éxito, o `None` en caso de error.
    """
    try:
        uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        db_name = os.getenv('DB_NAME', 'GanaderIA')
        # Forzar comprobación de conexión
        client.admin.command('ping')
        db = client[db_name]
        print("✓ Conexión exitosa a MongoDB.")
        return db
    except Exception as e:
        print(f"Error al conectar a MongoDB: {e}")
        return None




def leer_fuente_dron(ruta: str = 'FuenteDron.csv'):
    """Lee el archivo FuenteDron.csv con datos de zona y tipo de animal.
    
    Args:
        ruta: ruta del archivo CSV (por defecto 'FuenteDron.csv')
    
    Devuelve:
        DataFrame de pandas con las columnas: zona, tipo_animal
    """
    try:
        df = pd.read_csv(ruta)
        print(f"✓ Datos FuenteDron cargados: {len(df)} registros.")
        return df
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta}")
        return None
    except Exception as e:
        print(f"Error al leer FuenteDron: {e}")
        return None


def leer_datos_mercado(ruta: str = 'DatosMercado.csv'):
    """Lee el archivo DatosMercado.csv con datos de precios de productos.
    
    Args:
        ruta: ruta del archivo CSV (por defecto 'DatosMercado.csv')
    
    Devuelve:
        DataFrame de pandas con las columnas: elemento, precio_unidad, tipo_unidad
    """
    try:
        df = pd.read_csv(ruta)
        print(f"✓ Datos Mercado cargados: {len(df)} productos.")
        return df
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta}")
        return None
    except Exception as e:
        print(f"Error al leer DatosMercado: {e}")
        return None


def leer_estado_animales(ruta: str = 'EstadoAnimales.csv'):
    """Lee el archivo EstadoAnimales.csv con datos de temperatura y anomalías.
    
    Args:
        ruta: ruta del archivo CSV (por defecto 'EstadoAnimales.csv')
    
    Devuelve:
        DataFrame de pandas con las columnas: id_animal, temperatura, anomalias_fisicas
    """
    try:
        df = pd.read_csv(ruta)
        print(f"✓ Datos EstadoAnimales cargados: {len(df)} animales.")
        return df
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta}")
        return None
    except Exception as e:
        print(f"Error al leer EstadoAnimales: {e}")
        return None
    
def cargarDatos():
    # Prueba de lectura de datos
    print("\n--- Cargando datos de fuentes ---")
    print("Cargando datos del dron...")
    time.sleep(1.5)  # Simular tiempo de carga
    dron = leer_fuente_dron()
    print("Datos de dron cargados.")

    print("Cargando datos de mercado...")
    time.sleep(1.5)  # Simular tiempo de carga
    mercado = leer_datos_mercado()
    print("Datos de mercado cargados.")

    print("Cargando datos de estado de animales...")
    time.sleep(1.5)  # Simular tiempo de carga
    animales = leer_estado_animales()
    print("Datos de estado de animales cargados.")

    return dron, mercado, animales

def insertarDatos(db, datosDron, datosMercado, datosAnimales):
        # Insertar datos en MongoDB
    print("\n--- Insertando datos en MongoDB ---")
    insertar_fuente_dron(db, datosDron)
    insertar_datos_mercado(db, datosMercado)
    insertar_estado_animales(db, datosAnimales)
    print("\n✓ Datos almacenados exitosamente en MongoDB.")

def insertar_fuente_dron(db, df):
    """Inserta datos de FuenteDron en MongoDB.
    
    Args:
        db: instancia de base de datos MongoDB
        df: DataFrame con datos de FuenteDron
    """
    if df is None or db is None:
        print("Error: DataFrame o base de datos nulos.")
        return
    
    try:
        collection = db['fuente_dron']
        # Limpiar colección anterior
        collection.delete_many({})
        # Insertar nuevos datos
        registros = df.to_dict(orient='records')
        result = collection.insert_many(registros)
        print(f"✓ {len(result.inserted_ids)} registros insertados en 'fuente_dron'.")
    except Exception as e:
        print(f"Error al insertar FuenteDron en MongoDB: {e}")


def insertar_datos_mercado(db, df):
    """Inserta datos de Mercado en MongoDB.
    
    Args:
        db: instancia de base de datos MongoDB
        df: DataFrame con datos de DatosMercado
    """
    if df is None or db is None:
        print("Error: DataFrame o base de datos nulos.")
        return
    
    try:
        collection = db['datos_mercado']
        # Limpiar colección anterior
        collection.delete_many({})
        # Insertar nuevos datos
        registros = df.to_dict(orient='records')
        result = collection.insert_many(registros)
        print(f"✓ {len(result.inserted_ids)} productos insertados en 'datos_mercado'.")
    except Exception as e:
        print(f"Error al insertar DatosMercado en MongoDB: {e}")


def insertar_estado_animales(db, df):
    """Inserta datos de EstadoAnimales en MongoDB.
    
    Args:
        db: instancia de base de datos MongoDB
        df: DataFrame con datos de EstadoAnimales
    """
    if df is None or db is None:
        print("Error: DataFrame o base de datos nulos.")
        return
    
    try:
        collection = db['estado_animales']
        # Limpiar colección anterior
        collection.delete_many({})
        # Insertar nuevos datos
        registros = df.to_dict(orient='records')
        result = collection.insert_many(registros)
        print(f"✓ {len(result.inserted_ids)} animales insertados en 'estado_animales'.")
    except Exception as e:
        print(f"Error al insertar EstadoAnimales en MongoDB: {e}")


def contar_animales(db):
    """Cuenta animales almacenados en la colección `fuente_dron`.

    Devuelve un dict con total y conteo por tipo.
    """
    if db is None:
        print("Error: conexión a BD nula.")
        return None
    try:
        coll = db['fuente_dron']
        total = coll.count_documents({})
        pipeline = [{'$group': {'_id': '$tipo_animal', 'count': {'$sum': 1}}}]
        res = coll.aggregate(pipeline)
        por_tipo = {r['_id']: r['count'] for r in res}
        print(f"✓ Conteo animales - total: {total}; por tipo: {por_tipo}")
        return {'total': total, 'por_tipo': por_tipo}
    except Exception as e:
        print(f"Error al contar animales en MongoDB: {e}")
        return None


def generar_lista_productos_ejemplo():
    """Genera una lista de productos de ejemplo con cantidades.

    Cada elemento es un dict: {'elemento', 'cantidad', 'unidad'}
    """
    return [
        {'elemento': 'leche', 'cantidad': 200, 'unidad': 'litro'},
        {'elemento': 'lana', 'cantidad': 50, 'unidad': 'kilo'},
        {'elemento': 'carne', 'cantidad': 80, 'unidad': 'kilo'},
    ]


def contar_productos(productos):
    """Cuenta cantidades por producto en la lista de ejemplo.

    Devuelve dict con total_unidades (suma de cantidades) y por_elemento.
    """
    if not productos:
        print("No hay productos para contar.")
        return None
    por_elemento = {}
    total_unidades = 0
    for p in productos:
        nombre = p.get('elemento')
        cantidad = int(p.get('cantidad', 0))
        por_elemento[nombre] = por_elemento.get(nombre, 0) + cantidad
        total_unidades += cantidad
    print(f"✓ Conteo productos - total unidades: {total_unidades}; por elemento: {por_elemento}")
    return {'total_unidades': total_unidades, 'por_elemento': por_elemento}


def analizar_mercado(db):
    """Analiza el mercado y recomienda qué producto conviene vender.

    Reglas de referencia:
    - leche: recomendable si está a 2.5 €/litro o más
    - lana: recomendable si está a 10 €/kilo o más
    - carne: recomendable si está a más de 11 €/kilo
    """
    if db is None:
        print("No hay conexión a la base de datos para analizar el mercado.")
        return None

    try:
        documentos = list(db['datos_mercado'].find({}, {'_id': 0}))
        datos_mercado = pd.DataFrame(documentos)
    except Exception as e:
        print(f"Error al obtener datos de mercado desde MongoDB: {e}")
        return None

    if datos_mercado.empty:
        print("No hay datos de mercado disponibles para analizar.")
        return None

    umbrales = {
        'leche': {'umbral': 2.5, 'comparacion': lambda precio, umbral: precio >= umbral, 'texto': '2.5€/litro o más'},
        'lana': {'umbral': 10.0, 'comparacion': lambda precio, umbral: precio >= umbral, 'texto': '10€/kilo o más'},
        'carne': {'umbral': 11.0, 'comparacion': lambda precio, umbral: precio > umbral, 'texto': 'más de 11€/kilo'},
    }

    recomendaciones = []
    print("\n--- Análisis de seguimiento de mercado ---")
    for _, fila in datos_mercado.iterrows():
        producto = str(fila.get('elemento', '')).strip().lower()
        precio = float(fila.get('precio_unidad', 0))
        unidad = str(fila.get('tipo_unidad', '')).strip()

        if producto in umbrales:
            regla = umbrales[producto]
            if regla['comparacion'](precio, regla['umbral']):
                print(f"✓ {producto.capitalize()} a {precio}€/{unidad}: recomendable vender ({regla['texto']}).")
                recomendaciones.append({'producto': producto, 'precio': precio, 'unidad': unidad})
            else:
                print(f"- {producto.capitalize()} a {precio}€/{unidad}: no alcanza el umbral recomendado.")

    if recomendaciones:
        mejor = max(recomendaciones, key=lambda item: item['precio'])
        print(f"\nProducto más recomendable para vender ahora: {mejor['producto']} ({mejor['precio']}€/{mejor['unidad']}).")
    else:
        print("No hay productos que cumplan las condiciones de venta recomendada.")

    return recomendaciones

def menuGanaderIA():
    print("\n--- Menú de Gestión de Ganadería con IA ---")
    print("1. Gestionar cabaña ganadera")
    print("2. Seguimiento de mercado")
    print("3. Coordinación interganadera")
    print("4. Predicción de enfermedades")
    print("5. Salir")
    opcion = int(input("Seleccione una opción: "))
    return opcion

def ganaderIA(db):
    productos_ejemplo = generar_lista_productos_ejemplo()

    while opcion := menuGanaderIA():
        if opcion == 1:
            # Conteos para la cabaña ganadera
            print("\n--- Resumen de la cabaña ganadera ---")
            # Contar animales desde MongoDB
            contar_animales(db)
            contar_productos(productos_ejemplo)

        elif opcion == 2:
            analizar_mercado(db)
        elif opcion == 3:
            print("Funcionalidad de coordinación interganadera en desarrollo...")
        elif opcion == 4:
            print("Funcionalidad de predicción de enfermedades en desarrollo...")
        elif opcion == 5:
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del menú.")

def main():
    db = conectar_mongodb()
    if db:
        print('Base de datos seleccionada:', db.name)

    datosDron, datosMercado, datosAnimales = cargarDatos()
    insertarDatos(db, datosDron, datosMercado, datosAnimales)



    print("Gestión de datos completada.")
    ganaderIA(db)


if __name__ == '__main__':
    main()

    


