 # src/run_analisis.py
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
from funciones_logistica import (
    auditar_calidad,
    cargar_dataset,
    enriquecer_metricas,
    exportar_reportes_areas,
    guardar_resumen_joblib,
)

RUTA_DATA = Path("data/dataset_set_C_logistica_ultima_milla.xlsx")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

df = cargar_dataset(RUTA_DATA)
calidad = auditar_calidad(df)
df_enr = enriquecer_metricas(df)

exportar_reportes_areas(df_enr, OUT_DIR)
guardar_resumen_joblib(calidad, OUT_DIR / "resumen_urbanfast.joblib")

print("Auditoría de calidad:", calidad)

resumen_centro = (
    df_enr.groupby("centro_distribucion", as_index=True)[
        ["tiempo_promedio_entrega_hr", "tasa_entrega_efectiva", "incidencias", "costo_operativo_diario"]
    ]
    .mean()
)

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
resumen_centro["tiempo_promedio_entrega_hr"].plot(kind="bar", ax=axes[0, 0], title="Tiempo promedio entrega (hr)")
resumen_centro["tasa_entrega_efectiva"].plot(kind="bar", ax=axes[0, 1], title="Tasa de entrega efectiva")
resumen_centro["incidencias"].plot(kind="bar", ax=axes[1, 0], title="Incidencias promedio")
resumen_centro["costo_operativo_diario"].plot(kind="bar", ax=axes[1, 1], title="Costo operativo diario promedio")

for ax in axes.flat:
    ax.tick_params(axis="x", rotation=20)

plt.suptitle("Dashboard exploratorio — UrbanFast Logistics S. A.")
plt.tight_layout()
plt.savefig(OUT_DIR / "dashboard_exploratorio.png", dpi=150)