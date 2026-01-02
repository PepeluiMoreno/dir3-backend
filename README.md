# Proyecto DIR3 Backend (FastAPI + SQLAlchemy + PostgreSQL)

## Introducción
Este proyecto implementa un backend robusto para albergar la información descargable del **DIR3** (Directorio Común Oficial de Administraciones Públicas Españolas) [1]. Utiliza una arquitectura moderna basada en **FastAPI** para la API REST, **SQLAlchemy** como ORM y **PostgreSQL** como base de datos.

La característica principal de esta solución es la implementación de un **versionado temporal (SCD Tipo 2)** en las entidades principales (`UnidadOrganica` y `Oficina`), lo que permite rastrear los cambios históricos de cada registro a lo largo del tiempo.

## Estructura del Proyecto
```
dir3/
├── app/
│   ├── api/
│   │   └── main.py       # Lógica de la API REST con FastAPI
│   ├── database.py       # Configuración de la conexión a SQLAlchemy/PostgreSQL
│   ├── etl/
│   │   └── etl_process.py  # Script ETL para la carga y versionado de datos
│   └── models/
│       └── models.py     # Definición de los modelos de datos SQLAlchemy
└── README.md           # Documentación del proyecto
```

## Características Clave

| Característica | Descripción | Implementación |
| :--- | :--- | :--- |
| **Base de Datos** | PostgreSQL | Configurado en `app/database.py` |
| **ORM** | SQLAlchemy | Modelos definidos en `app/models/models.py` |
| **API Web** | FastAPI | Endpoints en `app/api/main.py` |
| **Versionado Temporal** | Seguimiento de cambios (SCD Tipo 2) | Campos `valido_desde` y `valido_hasta` en modelos |
| **Proceso ETL** | Carga y actualización incremental | Lógica en `app/etl/etl_process.py` |
| **Refresco Automático** | Actualización semanal de datos | Tarea programada con `schedule` (Cron) |

## Versionado Temporal (SCD Tipo 2)
Para cumplir con el requisito de rastrear la historia de los datos, se ha aplicado el patrón **Slowly Changing Dimension (SCD) Tipo 2**.

*   **`valido_desde`**: Fecha y hora en que esta versión del registro entró en vigor.
*   **`valido_hasta`**: Fecha y hora en que esta versión dejó de ser válida. Si es `NULL`, el registro es la versión **actual** y activa.

La API permite consultar tanto los registros actuales (por defecto) como el historial completo de una entidad.

## Proceso ETL y Refresco Semanal
El script `app/etl/etl_process.py` contiene la lógica para:
1.  Conectar a la base de datos y crear las tablas.
2.  Descargar los ficheros de datos (simulado en el código, pero listo para integrar la descarga real de XLSX).
3.  Comparar los datos entrantes con la versión activa en la base de datos.
4.  Si un registro ha cambiado, se "cierra" la versión antigua (`valido_hasta = ahora`) y se inserta una nueva versión (`valido_desde = ahora`, `valido_hasta = NULL`).
5.  Si un registro es nuevo, se inserta como versión activa.

El proceso ETL ha sido programado para ejecutarse automáticamente cada semana (domingo a las 00:00 UTC) mediante la siguiente configuración de cron: `0 0 0 * * 0`.

## Referencias
[1] Directorio Común de Unidades Orgánicas y Oficinas (DIR3) - Portal de la Administración Electrónica. URL: https://administracionelectronica.gob.es/ctt/dir3/descargas
