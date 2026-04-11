import osmnx as ox
import geopandas as gpd

# Download OSM data for the farm area (Vadodara, Gujarat, India)
place = "Vadodara, Gujarat, India"

# Download buildings
buildings = ox.features_from_place(place, tags={'building': True})

# Filter to only polygon geometries for shapefile compatibility
buildings = buildings[buildings.geometry.type.isin(['Polygon', 'MultiPolygon'])]

# Save as shapefile
buildings.to_file("data/osm_buildings.shp")

print("OSM buildings shapefile for farm area downloaded and saved to data/osm_buildings.shp")