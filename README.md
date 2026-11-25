# DataAqua – Huella hídrica del trigo en Sonora

Este repositorio contiene el procedimiento de cálculo de la **huella hídrica (HH) verde y azul** del trigo grano a nivel municipal en el estado de Sonora, para los ciclos agrícolas Otoño-Invierno comprendidos entre 2010-2011 y 2023-2024.

Las variables meteorológicas diarias se obtienen de la plataforma **NASA POWER**. La información de superficie, volumen de producción y rendimiento procede del **Servicio de Información Agroalimentaria y Pesquera (SIAP)**.

La tabla resumida generada (`CORE`) constituye el conjunto de datos de entrada para los experimentos de modelación predictiva registrados en MLflow.

---

## Estructura del repositorio

```
dataaqua-hh/
├── README.md
├── environment.yml          definición del ambiente conda "DataAqua"
├── config.py                rutas relativas y parámetros del cultivo
├── datos/
│   ├── nasa_power/<municipio>/<Muni>-FAO56-AAAA-BBBB.csv   series climáticas diarias por ciclo (72 municipios × 14 ciclos)
│   ├── coordenadas/SonoraLatLongAlt.csv                     latitud, longitud y altitud (z_m) de cada municipio
│   ├── siap/ProduccionAgricolaMunicipio_Sonora_Trigo_2010-2024.csv
│   └── diccionarios/Diccionario_FULL.xlsx, Diccionario_CORE.xlsx
├── notebooks/
│   └── 01_calculo_HH_trigo_Sonora.ipynb
└── salidas/                 (se genera durante la ejecución)
    ├── eto_diaria_por_ciclo/<municipio>/*-SALIDA.csv       excluida del control de versiones
    ├── Sonora_Trigo_2010-2024_FULL.csv                      un registro por municipio y ciclo (70 variables)
    └── Sonora_Trigo_2010-2024_CORE.csv                      mismos registros, 36 variables (entrada para MLflow)
```

Todas las rutas son relativas a la raíz del proyecto. El notebook localiza el archivo `config.py` en los directorios superiores y construye las rutas a partir de su ubicación. Esto permite ejecutar el proyecto en cualquier equipo sin modificar el código.

---

## Instrucciones de ejecución

```bash
# 1. Creación del ambiente (solo la primera vez)
module load conda            # solo si el sistema emplea módulos de entorno
conda env create -f environment.yml
conda activate DataAqua
python -m ipykernel install --user --name DataAqua --display-name "DataAqua"

# 2. Abrir notebooks/01_calculo_HH_trigo_Sonora.ipynb, seleccionar el kernel "DataAqua"
#    y ejecutar todas las celdas en orden.
```

La celda de rutas indica, para cada insumo, si fue localizado (`OK`) o no (`NO EXISTE`).

---

## Metodología

| Componente | Procedimiento |
|---|---|
| Evapotranspiración de referencia (ETo) | Ecuación FAO-56 Penman-Monteith a escala diaria, con flujo de calor del suelo G = 0 |
| Radiación neta de onda larga (Rnl) | FAO-56, Ec. 39, con radiación de cielo despejado **Rso** (Ec. 37); el cociente Rs/Rso se acota a un máximo de 1 |
| Coeficiente de cultivo (Kc) | **FAO-56 con interpolación lineal** (Ec. 66): constante en la etapa inicial, creciente en la de desarrollo, constante en la intermedia y decreciente en la final |
| Evapotranspiración del cultivo (ETc) | ETc = ETo × Kc |
| Precipitación efectiva (Pef) | Método simplificado FAO: Pef = f × P, con f = 0.8 si la precipitación total del ciclo es menor a 250 mm y f = 0.6 en caso contrario |
| ET verde y ET azul | ETverde = mín(ETc, Pef); ETazul = máx(ETc − Pef, 0) |
| Uso de agua del cultivo (UAC) | UAC = Σ ET (mm) × 10, expresado en m³/ha |
| Huella hídrica (HH) | HH = UAC / rendimiento (t/ha), expresada en m³/t |
| Rendimiento, superficie y volumen | Valores del SIAP correspondientes al **año de cosecha** (el ciclo 2010-2011 se asocia al año agrícola 2011) |

### Alternativas metodológicas

El notebook incluye, comentadas, variantes metodológicas alternativas. En cada caso solo una opción permanece activa.

- **Radiación:** se emplea la formulación **FAO-56 (Rso)**. Se conserva comentada la variante de la **UAMEX**, que sustituye Rso por la radiación extraterrestre Ra.
- **Coeficiente de cultivo:** se emplea la curva **FAO-56 con interpolación lineal**. Se conservan comentadas dos variantes:
  - **asignación por etapa sin interpolación**: kc_mid desde el inicio de la etapa de desarrollo y kc_end desde el inicio de la etapa final;
  - **tres tramos constantes de 25%, 50% y 25% del ciclo**, empleada por la UAMEX (por ejemplo, en Cajeme: 43, 86 y 43 días).

Para cambiar de alternativa, se comenta la opción activa y se habilita la deseada en la celda correspondiente.

---

## Supuestos

- Se adopta un **calendario agrícola fijo** para todos los municipios y años: siembra el 30 de octubre y cosecha el 19 de abril, lo que equivale a aproximadamente 172 días.
- Las **etapas fenológicas** tienen una duración de 31, 47, 63 y 31 días. Los **coeficientes de cultivo** son 0.30, 1.15 y 0.25 (FAO-56, Cuadro 12, trigo).
- Solo se procesan los municipios con producción registrada de trigo grano en el SIAP (40 de 72).
- Se excluyen los ciclos sin producción reportada en su año de cosecha, lo que da un total de 362 ciclos válidos.
- La precipitación efectiva se estima con el método simplificado FAO sobre el total del ciclo.
- Las condiciones climáticas de cada municipio se representan mediante un único punto, definido en `SonoraLatLongAlt.csv`.

Los parámetros del cultivo se definen en `config.py`.

---

## Fuentes de información

- **NASA POWER** (Prediction Of Worldwide Energy Resources), servicio de datos diarios por punto. Variables: T2M_MAX, T2M_MIN, RH2M, WS2M, ALLSKY_SFC_SW_DWN, ALLSKY_SFC_LW_DWN y PRECTOTCORR.
- **SIAP**, cierre de la producción agrícola municipal: trigo grano, estado de Sonora, ciclo Otoño-Invierno, modalidad de riego.
- **OpenTopoData**, para la altitud de las coordenadas de cada municipio.

---

## Licencia

El código de este repositorio se distribuye bajo la licencia MIT (véase `LICENSE`). Los datos de NASA POWER y del SIAP se rigen por las condiciones de uso de sus respectivas fuentes.
