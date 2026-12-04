import geopandas as gpd
from datetime import datetime, timezone
import numpy as np
import pandas as pd
import fiona


presence_json = "/Users/priyarajeev/kelp/presence_data.geojson"
presence_gdf = gpd.read_file(presence_json)
print("Examining kelp presence data...\n")
print(presence_gdf.info(), "\n")

health_json = "/Users/priyarajeev/kelp/health_data.geojson"
health_gdf = gpd.read_file(presence_json)
print("Examining kelp health info...\n")
print(health_gdf.info(), "\n")