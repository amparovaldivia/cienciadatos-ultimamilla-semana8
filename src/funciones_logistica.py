# src/funciones_logistica.py
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from scipy import stats


def cargar_dataset(ruta_xlsx: str | Path, hoja: str = "Sheet1") -> pd.DataFrame:
    df = pd.read_excel(ruta_xlsx, sheet_name=hoja)
    df["fecha_registro"] = pd.to_datetime(df["fecha_registro"], errors="coerce")
    return df


def auditar_calidad(df: pd.DataFrame) -> dict:
    cols_num = [
        "envios_programados",
        "envios_entregados",
        "tiempo_promedio_entrega_hr",
        "incidencias",
        "costo_operativo_diario",
        "vehiculos_en_ruta",
    ]
    outliers_z = {}
    for col in cols_num:
        serie = df[col].dropna().to_numpy(dtype=float)
        if len(serie) > 2 and np.std(serie, ddof=1) > 0:
            z = np.abs(stats.zscore(serie, ddof=1))
            outliers_z[col] = int(np.sum(z > 3))
        else:
            outliers_z[col] = 0

    entregados_mayor_prog = int((df["envios_entregados"] > df["envios_programados"]).sum())
    tiempos_no_positivos = int((df["tiempo_promedio_entrega_hr"] <= 0).sum())
    costos_no_positivos = int((df["costo_operativo_diario"] <= 0).sum())

    return {
        "filas": int(len(df)),
        "columnas": int(df.columns.size),
        "nulos_total": int(df.isna().sum().sum()),
        "duplicados_exactos": int(df.duplicated().sum()),
        "entregados_mayor_programados": entregados_mayor_prog,
        "tiempos_no_positivos": tiempos_no_positivos,
        "costos_no_positivos": costos_no_positivos,
        "outliers_z_gt_3": outliers_z,
        "valores_cumplimiento_plazo": df["cumplimiento_plazo"].value_counts(dropna=False).to_dict(),
    }


def enriquecer_metricas(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    prog = out["envios_programados"].to_numpy(dtype=float)
    ent = out["envios_entregados"].to_numpy(dtype=float)
    out["tasa_entrega_efectiva"] = np.where(prog > 0, ent / prog, np.nan)
    out["costo_por_entrega"] = np.where(ent > 0, out["costo_operativo_diario"] / ent, np.nan)
    return out


def exportar_reportes_areas(df: pd.DataFrame, out_dir: str | Path = "outputs") -> None:
    destino = Path(out_dir)
    destino.mkdir(parents=True, exist_ok=True)

    cols_op = [
        "fecha_registro",
        "centro_distribucion",
        "zona_reparto",
        "envios_programados",
        "envios_entregados",
        "tasa_entrega_efectiva",
        "tiempo_promedio_entrega_hr",
        "incidencias",
        "vehiculos_en_ruta",
    ]
    cols_gc = [
        "fecha_registro",
        "centro_distribucion",
        "costo_operativo_diario",
        "costo_por_entrega",
        "cumplimiento_plazo",
        "envios_entregados",
    ]

    df[cols_op].to_excel(destino / "reporte_operaciones.xlsx", index=False)
    df[cols_gc].to_excel(destino / "reporte_gestion_control.xlsx", index=False)


def guardar_resumen_joblib(resumen: dict, ruta_salida: str | Path = "outputs/resumen_urbanfast.joblib") -> None:
    ruta = Path(ruta_salida)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(resumen, ruta)

   