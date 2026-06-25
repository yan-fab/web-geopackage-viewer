import sqlite3

file_path = "camada_sismigra_bolivianos_totais.gpkg"
conn = sqlite3.connect(file_path)
cursor = conn.cursor()

# Check layers
cursor.execute("SELECT table_name, data_type, srs_id FROM gpkg_contents;")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()
