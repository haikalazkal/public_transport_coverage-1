from pathlib import Path
import io
import json
import zipfile
import requests
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "data" / "dki"
OUT.mkdir(parents=True, exist_ok=True)

ARC = "https://services8.arcgis.com/mpSDBlkEzjS62WgX/ArcGIS/rest/services/TransJakarta_Network/FeatureServer"
KEL = "https://services8.arcgis.com/mpSDBlkEzjS62WgX/ArcGIS/rest/services/Batas_Kelurahan_Provinsi_DKI_Jakarta/FeatureServer/0/query"
GTFS = "https://gtfs.transjakarta.co.id/files/file_gtfs.zip"


def get_json(url, params=None):
    r = requests.get(url, params=params, timeout=90)
    r.raise_for_status()
    return r.json()


def save_geojson(url, output):
    params = {"where": "1=1", "outFields": "*", "returnGeometry": "true", "f": "geojson"}
    data = get_json(url, params)
    Path(output).write_text(json.dumps(data), encoding="utf-8")
    print("saved:", output)


def download_gtfs():
    print("Downloading official TransJakarta GTFS...")
    r = requests.get(GTFS, timeout=120)
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    gtfs_dir = OUT / "gtfs"
    gtfs_dir.mkdir(exist_ok=True)
    z.extractall(gtfs_dir)
    print("saved GTFS to:", gtfs_dir)
    return gtfs_dir


def gtfs_to_app_files(gtfs_dir):
    stops = pd.read_csv(gtfs_dir / "stops.txt")
    stops = stops.rename(columns={
        "stop_id": "halte_id",
        "stop_name": "nama",
        "stop_lat": "lat",
        "stop_lon": "lon",
    })
    stops[["halte_id", "nama", "lat", "lon"]].drop_duplicates("halte_id").to_csv(
        OUT / "halte.csv", index=False
    )

    # Shapes can be reconstructed into route LineStrings later from shapes.txt.
    # Keep the original GTFS files because they contain the authoritative route geometry.
    print("saved:", OUT / "halte.csv")


def main():
    # Bus stops and bus routes from the public TransJakarta Network service.
    save_geojson(f"{ARC}/0", OUT / "halte_arcgis.geojson")
    save_geojson(f"{ARC}/1", OUT / "rute.geojson")

    # DKI kelurahan polygons; these are the spatial base layer.
    save_geojson(KEL, OUT / "kelurahan_dki.geojson")

    gtfs_dir = download_gtfs()
    gtfs_to_app_files(gtfs_dir)

    print("\nNEXT STEP")
    print("1. Download Data Penduduk from:")
    print("   https://satudata.jakarta.go.id/dataset/data-penduduk")
    print("2. Save it as data/dki/populasi_rt.csv")
    print("3. Aggregate population to kelurahan and save as data/dki/populasi_kelurahan.csv")
    print("4. Filter/prepare residential polygons from RDTR or another documented land-use layer.")
    print("5. Save final residential polygons as data/dki/permukiman.geojson")


if __name__ == "__main__":
    main()
