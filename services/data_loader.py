import pandas as pd
import geopandas as gpd


def load_halte(path):
    df = pd.read_csv(path)
    required = ["halte_id", "nama", "latitude", "longitude"]
    for col in required:
        if col not in df.columns:
            raise ValueError(f"Kolom {col} tidak ditemukan pada halte.csv")

    df = df.drop_duplicates(subset=["halte_id"]).copy()
    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
    df = df.dropna(subset=["latitude", "longitude"])
    df = df[df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)]

    if "frekuensi_harian" not in df.columns:
        df["frekuensi_harian"] = 0

    return gpd.GeoDataFrame(
        df,
        geometry=gpd.points_from_xy(df["longitude"], df["latitude"]),
        crs="EPSG:4326"
    )


def load_routes(path):
    df = pd.read_csv(path)
    if "geometry" not in df.columns:
        raise ValueError("Kolom geometry tidak ditemukan pada rute.csv")

    if "frekuensi_harian" not in df.columns:
        df["frekuensi_harian"] = 0

    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.GeoSeries.from_wkt(df["geometry"]),
        crs="EPSG:4326"
    )
    return gdf


def load_populasi(path):
    df = pd.read_csv(path)
    if "wilayah" not in df.columns or "jumlah_penduduk" not in df.columns:
        raise ValueError("populasi.csv harus memiliki wilayah dan jumlah_penduduk")
    df["jumlah_penduduk"] = pd.to_numeric(df["jumlah_penduduk"], errors="coerce").fillna(0)
    return df


def load_permukiman(path):
    gdf = gpd.read_file(path)

    if "wilayah" not in gdf.columns:
        raise ValueError("permukiman.geojson harus memiliki property wilayah")

    gdf = gdf[gdf.geometry.notna()].copy()
    gdf = gdf[gdf.geometry.is_valid].copy()

    if gdf.crs is None:
        gdf = gdf.set_crs("EPSG:4326")
    else:
        gdf = gdf.to_crs("EPSG:4326")

    return gdf
