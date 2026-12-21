# Informe Final — UrbanFast Logistics S. A. (Semana 8)

## 1. Contexto y objetivo
Análisis reproducible de la operación de última milla solicitada por la Ing. Marcela Paredes Lagos, integrando auditoría de calidad, reportes diferenciados y visualización exploratoria.

## 2. Evaluación de calidad de datos (`dataset_set_C_logistica_ultima_milla.xlsx`)
- **Dimensión:** 200 registros y 10 variables.
- **Completitud y unicidad:** 0 valores nulos y 0 duplicados exactos.
- **Rangos y atípicos:** 0 tiempos no positivos, 0 costos no positivos y 0 valores atípicos con `|z| > 3` en las variables numéricas.
- **Regla de negocio crítica:** 85 filas presentan `envios_entregados > envios_programados`, elevando la tasa de entrega efectiva sobre `1,0` (~1,2) en CD Centro, CD Norte y CD Sur.
- **Cumplimiento de plazo:** 100 registros `Cumple` y 100 `No cumple` (50/50).

## 3. Resultados del análisis y entregables
- **Operaciones (`outputs/reporte_operaciones.xlsx`):** seguimiento por centro, zona, envíos, tiempos, incidencias y vehículos en ruta.
- **Gestión y Control (`outputs/reporte_gestion_control.xlsx`):** costos operativos diarios, cumplimiento de plazo y volumen de entregas.
- **Persistencia (`outputs/resumen_urbanfast.joblib`):** respaldo serializado de métricas y auditoría.
- **Dashboard (`outputs/dashboard_exploratorio.png`):** comparativa por centro de distribución generada con backend `Agg`.

## 4. Riesgos y siguientes pasos
Validar con Operaciones el origen de las 85 filas con exceso de entregas (reprogramaciones, imputación tardía o códigos duplicados) y cruzar `centro_distribucion` + `zona_reparto` + `cumplimiento_plazo` antes de reasignar flota.