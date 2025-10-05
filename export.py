import json
import csv

# Cargar datos desde metrics.json
with open("metrics.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Crear archivo CSV
with open("export.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Intent", "Timestamp"])
    for item in data.get("historial", []):
        writer.writerow([item["intent"], item["timestamp"]])

print("✅ Exportación completada: export.csv")
