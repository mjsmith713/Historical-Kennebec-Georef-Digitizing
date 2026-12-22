Engineering & Cartographic Audit Journal: Historical Kennebec County & Readfield (1856–1879)


Entry 1 — Town-Scale Georeferencing & Polynomial Order Trade-Offs (1879 Readfield Plate)

• Objective: Register the 1879 Town of Readfield atlas plate (p81_Town_of_Readfield_Wayne_Village_Kennebec.jpg) to NAD83 / UTM Zone 19N (EPSG:26919) using invariant road and railroad intersections.
• Methodology & Findings:
	• Established initial baseline with Polynomial 1 (Affine) across 6 central intersections (Readfield Corner, Readfield Depot railroad crossing, Kents Hill, East Readfield), observing 8–13 px residual distortion caused by 19th-century atlas paper curvature.
	• Added 3 outer-perimeter intersections along northern (Torsey Pond / North Rd) and eastern town approaches (9 active GCPs total) and upgraded to Polynomial 2 (Quadratic) with Cubic (4x4) resampling (3.38 m/px).
	• Clipped out the unanchored Wayne Village inset map (readfield_1879_clipped.tif), yielding an overall Root Mean Square Error (RMSE) of 7.25 meters (~2.14 pixels) across a 9.94 km x 7.92 km footprint.

Entry 2 — Topological Vector Digitizing & GeoPandas Network Audit (historic_roads_1879)

• Objective: Digitize the 1879 Readfield transportation network cleanly without topological gaps (dangles) and quantify historic road and railroad mileage.
• Methodology & Findings:
	• Created readfield_1879_digitized.gpkg (LineString, EPSG:26919) with structured attributes (road_name, feature_type, status_2026, notes).
	• Enabled Snapping (10 px vertex & segment tolerance) and Topological Editing in QGIS 3.44, digitizing 19 historic segments: 17 Public Roads (8.997 km / 5.591 mi) and 2 Maine Central Railroad segments (2.050 km / 1.274 mi), totaling 11.047 km (6.865 mi).
	• Exported historic_roads_1879.geojson in WGS84 (EPSG:4326) for web-map rendering.

Entry 3 — County-Wide Folded Wall Map Rubber-Sheeting (1856 J. Chace Kennebec County Map)

• Objective: Georeference the large, folded 1856 J. Chace wall map of Kennebec County (49.71 km x 55.72 km footprint) and compare transformation models against the bound 1879 town plate.
• Methodology & Findings:
	• Placed 8 downtown road intersections across all four county quadrants (Waterville, Clinton, Belgrade, Readfield, Wayne, Augusta, Monmouth, Gardiner, Pittston), strictly avoiding shifting town borders and shoreline approximations.
	• Under linear Polynomial 1, severe paper-fold distortion produced 72.75 px residuals. Switching to Thin Plate Spline (TPS) rubber-sheet transformation absorbed localized crease warping cleanly (4.05 m/px resolution, 0.00 m exact control-point interpolation), verified visually against modern OpenStreetMap hydrography and road corridors.
	• Produced a 300-DPI cartographic print layout (Kennebec_1856_Georef_Layout.png) featuring 10,000 m (10 km) UTM grid lines, metric scale bar, and a statewide Maine locator inset.
