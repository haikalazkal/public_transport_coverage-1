import geopandas as gpd

ANALYSIS_CRS = "EPSG:32748"


def create_service_buffer(halte, radius=1000):
    projected = halte.to_crs(ANALYSIS_CRS).copy()
    projected["geometry"] = projected.geometry.buffer(radius)
    return projected


def calculate_coverage(permukiman, halte, radius=1000):
    settlement = permukiman.to_crs(ANALYSIS_CRS).copy()
    buffers = create_service_buffer(halte, radius)

    union_buffer = buffers.geometry.union_all()

    settlement["luas_wilayah"] = settlement.geometry.area
    settlement["geometry_coverage"] = settlement.geometry.intersection(union_buffer)
    settlement["luas_terlayani"] = settlement["geometry_coverage"].area

    settlement["persentase_cakupan"] = (
        settlement["luas_terlayani"] /
        settlement["luas_wilayah"].replace(0, float("nan")) *
        100
    ).fillna(0).clip(0, 100)

    return settlement


def to_web_crs(gdf):
    return gdf.to_crs("EPSG:4326")
