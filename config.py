"""
Configuración del proyecto DataAqua: cálculo de la huella hídrica (HH) del trigo grano en Sonora.

Este módulo centraliza las rutas de entrada y salida, así como los parámetros del cultivo.
Todas las rutas se definen de forma relativa a la ubicación de este archivo, lo que permite
ejecutar el proyecto en cualquier equipo sin modificar el código.

Los notebooks localizan este archivo de manera automática buscando en los directorios superiores.
"""
from pathlib import Path

# ----------------------------------------------------------------------
# Raíz del proyecto: directorio que contiene este archivo
# ----------------------------------------------------------------------
RAIZ = Path(__file__).resolve().parent

# ----------------------------------------------------------------------
# Datos de entrada (incluidos en el repositorio, directorio datos/)
# ----------------------------------------------------------------------
DATOS = RAIZ / "datos"

# Series climáticas diarias de NASA POWER por municipio y ciclo agrícola.
# Estructura: nasa_power/<municipio>/<Muni>-FAO56-AAAA-BBBB.csv
RUTA_NASA = DATOS / "nasa_power"

# Coordenadas geográficas y altitud de cada municipio (entidad, municipio, lat, lon, z_m).
RUTA_COORDS = DATOS / "coordenadas" / "SonoraLatLongAlt.csv"

# Cierre de la producción agrícola municipal del SIAP: trigo grano, Sonora, 2010-2024.
RUTA_SIAP = DATOS / "siap" / "ProduccionAgricolaMunicipio_Sonora_Trigo_2010-2024.csv"

# Diccionarios de variables de las tablas de salida.
RUTA_DICCIONARIOS = DATOS / "diccionarios"

# ----------------------------------------------------------------------
# Salidas (se generan durante la ejecución)
# ----------------------------------------------------------------------
SALIDAS = RAIZ / "salidas"

# Resultados diarios por municipio y ciclo agrícola.
# Estructura: <municipio>/<Muni>-FAO56-AAAA-BBBB-SALIDA.csv
# Este directorio se excluye del control de versiones porque se regenera en cada ejecución.
RUTA_SALIDA_DIARIA = SALIDAS / "eto_diaria_por_ciclo"

# Tabla completa (un registro por municipio y ciclo) y tabla resumida,
# esta última empleada como entrada para la modelación en MLflow.
RUTA_FULL = SALIDAS / "Sonora_Trigo_2010-2024_FULL.csv"
RUTA_CORE = SALIDAS / "Sonora_Trigo_2010-2024_CORE.csv"

# ----------------------------------------------------------------------
# Parámetros del cultivo (supuestos fijos; véase README.md)
# ----------------------------------------------------------------------
# Nombre del cultivo tal como aparece en el campo Nomcultivo del SIAP.
CULTIVO = "Trigo grano"

# Calendario agrícola fijo del ciclo Otoño-Invierno: siembra el 30 de octubre, cosecha el 19 de abril.
CALENDARIO = {"start_mmdd": (10, 30), "end_mmdd": (4, 19)}

# Duración de las etapas fenológicas FAO-56, en días: inicial, desarrollo, intermedia y final.
DUR_ETAPAS = (31, 47, 63, 31)

# Coeficientes de cultivo FAO-56 para trigo (Cuadro 12): etapa inicial, intermedia y final.
KC = {"ini": 0.30, "mid": 1.15, "end": 0.25}
