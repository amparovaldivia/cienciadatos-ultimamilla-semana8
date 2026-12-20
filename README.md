```text
cienciadatos_ultimamilla_semana8/
├── data/
│   └── dataset_set_C_logistica_ultima_milla.xlsx
├── docs/
│   └── perfil_dataset.md
├── outputs/
│   ├── dashboard_exploratorio.png
│   ├── reporte_gestion_control.xlsx
│   ├── reporte_operaciones.xlsx
│   └── resumen_urbanfast.joblib
├── src/
│   ├── funciones_logistica.py
│   └── run_analisis.py
├── .gitignore
└── .venv/   # Entorno local (ignorado por Git)
```

# Análisis de Distribución de Última Milla — UrbanFast Logistics S. A.

Proyecto analítico reproducible correspondiente a la **Semana 8 de Ciencia de Datos (IACC)**, orientado a examinar el desempeño operacional de última milla a partir de los registros de `dataset_set_C_logistica_ultima_milla.xlsx`.

## Estructura del repositorio

```text
cienciadatos_ultimamilla_semana8/
├── data/
│   └── dataset_set_C_logistica_ultima_milla.xlsx   # Fuente de datos oficial
├── docs/
│   └── perfil_dataset.md                           # Perfilado automático en Markdown
├── outputs/
│   ├── dashboard_exploratorio.png                  # Visualización comparativa por centro
│   ├── reporte_operaciones.xlsx                    # Salida Área de Operaciones
│   ├── reporte_gestion_control.xlsx                # Salida Área de Gestión y Control
│   └── resumen_urbanfast.joblib                    # Persistencia de métricas y auditoría
├── src/
│   ├── funciones_logistica.py                      # Funciones modulares reutilizables
│   └── run_analisis.py                             # Script principal de ejecución
├── .gitignore                                      # Exclusión de temporales y entorno virtual
├── README.md                                       # Documentación general del proyecto
└── .venv/                                          # Entorno local (ignorado por Git)
```

## Requisitos y ejecución reproducible

1. Crear y activar el entorno virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Instalar dependencias:
   ```bash
   python -m pip install pandas openpyxl numpy scipy joblib matplotlib
   ```
3. Ejecutar el pipeline completo:
   ```bash
   PYTHONPATH=src python src/run_analisis.py
   ```

## Principales hallazgos de auditoría

- **Integridad estructural:** 200 registros y 10 variables, 0 valores nulos, 0 duplicados exactos y 0 valores atípicos con `|z| > 3`.
- **Regla de negocio crítica:** 85 filas presentan `envios_entregados > envios_programados`, lo que explica por qué la tasa de entrega efectiva supera `1.0` en los tres centros de distribución (CD Centro, CD Norte y CD Sur) y exige validar el origen del dato antes de tomar decisiones de capacidad.
- **Cumplimiento de plazo:** 100 registros `Cumple` y 100 `No cumple` (distribución exacta 50/50).

## Entregables generados (`outputs/`)

- **`reporte_operaciones.xlsx`**: variables operativas para el Área de Operaciones (fecha, centro, zona, envíos programados y entregados, tiempos, incidencias y vehículos en ruta).
- **`reporte_gestion_control.xlsx`**: métricas de seguimiento para el Área de Gestión y Control (costos operativos diarios, cumplimiento de plazo y volumen de entregas).
- **`dashboard_exploratorio.png`**: gráficos comparativos por centro de distribución generados con backend no interactivo (`Agg`).
- **`resumen_urbanfast.joblib`**: respaldo serializado de los resultados de auditoría y métricas clave.