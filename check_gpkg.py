import geopandas as gpd
import fiona

file_path = "camada_sismigra_bolivianos_totais.gpkg"
layers = fiona.listlayers(file_path)
print(f"Layers: {layers}")

for layer in layers:
    gdf = gpd.read_file(file_path, layer=layer)
    print(f"Layer: {layer}, CRS: {gdf.crs}")
