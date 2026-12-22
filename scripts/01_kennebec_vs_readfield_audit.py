import pandas as pd
import numpy as np
import rasterio
from pathlib import Path

datasets = [
    (
        "1879 Readfield Town Atlas (Polynomial 2)",
        Path(r"S:/Historical_Readfield_Georef/outputs/readfield_1879_clipped.tif"),
        Path(r"S:/Historical_Readfield_Georef/outputs/readfield_1879.points"),
    ),
    (
        "1856 Kennebec Wall Map (Thin Plate Spline)",
        Path(r"S:/Historical_Kennebec_Georef/outputs/Kennebec_1856_Georef.tif"),
        Path(r"S:/Historical_Kennebec_Georef/outputs/kennebec_1856.points"),
    ),
]

for label, tif_path, pts_path in datasets:
    print(f"\n=== {label} ===")
    with rasterio.open(tif_path) as src:
        print(f"CRS: {src.crs} | Dimensions: {src.width}x{src.height} px | Pixel Size: {src.res[0]:.2f} m")
    df = pd.read_csv(pts_path, comment="#")
    active_gcps = df[df["enable"] == 1] if "enable" in df.columns else df
    easting_km = (active_gcps["mapX"].max() - active_gcps["mapX"].min()) / 1000.0
    northing_km = (active_gcps["mapY"].max() - active_gcps["mapY"].min()) / 1000.0
    print(f"Active GCPs: {len(active_gcps)} | Spatial Footprint: {easting_km:.2f} km E-W x {northing_km:.2f} km N-S")
    if {"dX", "dY"}.issubset(active_gcps.columns) and not active_gcps[["dX", "dY"]].isna().all().all():
        rmse_m = np.sqrt(np.mean(active_gcps["dX"]**2 + active_gcps["dY"]**2))
        print(f"Computed RMSE: {rmse_m:.2f} meters")
