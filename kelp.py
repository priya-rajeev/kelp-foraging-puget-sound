import geopandas as gpd

'''
Let's import the data files needed for the analysis 
TODO: replace this with automated pulling from DOH and WA DFW eventually
'''
presence_json = "/Users/priyarajeev/kelp-foraging-puget-sound/presence_data.geojson"
presence_gdf = gpd.read_file(presence_json)
print("Examining kelp presence data...\n")
print(presence_gdf.info(), "\n")

health_json = "/Users/priyarajeev/kelp-foraging-puget-sound/health_data.geojson"
health_gdf = gpd.read_file(presence_json)
print("Examining kelp health info...\n")
print(health_gdf.info(), "\n")