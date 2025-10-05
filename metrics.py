from datetime import datetime
import json
import os

METRICS_FILE = "metrics.json"

# Cargar métricas desde archivo o crear nuevas
if os.path.exists(METRICS_FILE):
    with open(METRICS_FILE, "r", encoding="utf-8") as f:
        metrics = json.load(f)
else:
    metrics = {
        "clientes_atendidos": 0,
        "intenciones": {},
        "historial": []
    }

def log_interaction(intent):
    metrics["clientes_atendidos"] += 1
    metrics["intenciones"][intent] = metrics["intenciones"].get(intent, 0) + 1

    # Guardar fecha de interacción
    metrics["historial"].append({
        "intent": intent,
        "timestamp": datetime.now().isoformat()
    })

    with open(METRICS_FILE, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)
    print(f"[{datetime.now()}] Intento registrado: {intent}")

def get_metrics():
    return metrics
