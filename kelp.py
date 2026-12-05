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
health_gdf = gpd.read_file(health_json)
print("Examining kelp health info...\n")
print(health_gdf.info(), "\n")


'''
Now let's merge the two, based on overlapping geometries
'''
print("Attempting to merge with sjoin...\n")
health_gdf.to_crs(epsg=3857, inplace=True)
presence_gdf.to_crs(epsg=3857, inplace=True)
merged_gdf = gpd.sjoin(presence_gdf, health_gdf, how="inner", predicate="intersects")
print(merged_gdf.info(), "\n")

'''
After getting our merged results, let's see how many locations have a healthy kelp presence
'''
print('Number of locations w sufficient healthy kelp: ', len(merged_gdf.loc[(merged_gdf['coverage_category'] >= 1) & (merged_gdf['DFWOpen'] == 1)]))




'''
!!!!! WIP below this point, ignore for now !!!!
'''
# print("Attempting to merge with percent overlap...\n")
# health_gdf_proj = health_gdf.to_crs(epsg=3857)
# presence_gdf_proj = presence_gdf.to_crs(epsg=3857)

# print(health_gdf.crs)
# print(presence_gdf.crs)

# presence_gdf_proj['area_a'] = presence_gdf_proj.geometry.area
# intersections = gpd.overlay(presence_gdf_proj, health_gdf_proj, how='intersection')

# # Calculate overlap percentage relative to gdf_a
# intersections['overlap_pct'] = intersections.geometry.area / intersections['area_a']
# matches = intersections[intersections['overlap_pct'] >= 0.80]
# print(matches.info())