import pandas as pd
import numpy as np
import geopandas as gpd
import rasterio
from pathlib import Path

base_dir = Path(r"S:/Historical_Readfield_Georef")
points_file = base_dir / "outputs" / "readfield_1879.points"
clipped_tif = base_dir / "outputs" / "readfield_1879_clipped.tif"
digitized_gpkg = base_dir / "outputs" / "digitized" / "readfield_1879_digitized.gpkg"
out_geojson = base_dir / "outputs" / "historic_roads_1879.geojson"

# Phase 1: Metrology RMSE Audit of 1879 Georeferencer GCPs
gcp_df = pd.read_csv(points_file, comment="#")
print(f"Loaded {len(gcp_df)} Ground Control Points | Columns: {list(gcp_df.columns)}")
if {"dX", "dY"}.issubset(gcp_df.columns):
    rmse_m = np.sqrt(np.mean(gcp_df["dX"]**2 + gcp_df["dY"]**2))
    print(f"Polynomial 2 Georeferencing RMSE: {rmse_m:.2f} meters")

# Phase 2: Rasterio Verification of Clipped 1879 GeoTIFF
with rasterio.open(clipped_tif) as src:
    print(f"Raster CRS: {src.crs} | Dimensions: {src.width}x{src.height} px | Pixel Size: {src.res[0]:.2f} m")

# Phase 3: GeoPandas Length & Network Audit + Web GeoJSON Export
roads = gpd.read_file(digitized_gpkg, layer="historic_roads_1879")
roads["length_km"] = (roads.geometry.length / 1000.0).round(3)
roads["length_mi"] = (roads.geometry.length / 1609.344).round(3)
print("\n1879 Digitized Network Summary:")
print(roads.groupby(["feature_type", "status_2026"])[["length_km", "length_mi"]].agg(["count", "sum"]))
roads.to_crs("EPSG:4326").to_file(out_geojson, driver="GeoJSON")
print(f"\nExported interactive GitHub GeoJSON to: {out_geojson}")
