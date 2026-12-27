import json
import pandas as pd
from .geospatial import calculate_coverage, to_web_crs


def coverage_status(value):
    if value <= 0:
        return "Tidak Terlayani"
    if value < 50:
        return "Cakupan Rendah"
    if value < 80:
        return "Cakupan Sedang"
    return "Cakupan Tinggi"


def run_coverage_analysis(halte, routes, populasi, permukiman, radius=1000):
    result = calculate_coverage(
        permukiman=permukiman,
        halte=halte,
        radius=radius
    )

    pop = populasi.groupby("wilayah", as_index=False)["jumlah_penduduk"].sum()
    result = result.merge(pop, on="wilayah", how="left")
    result["jumlah_penduduk"] = result["jumlah_penduduk"].fillna(0)

    # Frekuensi rute per wilayah. Jika rute tidak memiliki kolom wilayah,
    # total frekuensi digunakan sebagai indikator frekuensi sistem.
    total_frequency = float(pd.to_numeric(
        routes["frekuensi_harian"], errors="coerce"
    ).fillna(0).sum())

    result["frekuensi"] = total_frequency
    result["status"] = result["persentase_cakupan"].apply(coverage_status)

    total_area = float(result["luas_wilayah"].sum())
    total_covered = float(result["luas_terlayani"].sum())

    kpi = {
        "jumlah_halte": int(len(halte)),
        "persentase_luas_terlayani": round(
            (total_covered / total_area * 100) if total_area else 0, 2
        ),
        "frekuensi": round(total_frequency, 2),
        "wilayah_tidak_terlayani": int(
            (result["persentase_cakupan"] <= 0).sum()
        )
    }

    return result, kpi


def build_route_geojson(routes):
    web_routes = to_web_crs(routes)
    return json.loads(web_routes.to_json())
