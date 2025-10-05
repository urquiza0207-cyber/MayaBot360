from flask import Flask, request, jsonify, render_template, Response
from utils import detect_intent, generate_response
from metrics import log_interaction, get_metrics
from collections import Counter
from datetime import datetime
import csv
from io import StringIO

app = Flask(__name__)

# Ruta principal del chatbot (API)
@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    intent = detect_intent(user_input)
    response = generate_response(intent)
    log_interaction(intent)
    return jsonify({"response": response})

# Panel de métricas
@app.route('/metrics')
def metrics_dashboard():
    data = get_metrics()
    return render_template("metrics.html", data=data)

# Filtro por fecha para historial
@app.route('/metrics/filter', methods=['GET'])
def metrics_filter():
    start = request.args.get('start')
    end = request.args.get('end')
    data = get_metrics()

    filtered = []
    for item in data.get("historial", []):
        timestamp = item["timestamp"]
        if start and timestamp < start:
            continue
        if end and timestamp > end:
            continue
        filtered.append(item)

    return render_template("filtered.html", data=filtered, start=start, end=end)

# Exportar historial filtrado a CSV
@app.route('/metrics/export')
def export_filtered():
    start = request.args.get('start')
    end = request.args.get('end')
    data = get_metrics()

    filtered = []
    for item in data.get("historial", []):
        timestamp = item["timestamp"]
        if start and timestamp < start:
            continue
        if end and timestamp > end:
            continue
        filtered.append(item)

    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Intent", "Timestamp"])
    for item in filtered:
        writer.writerow([item["intent"], item["timestamp"]])

    response = Response(output.getvalue(), mimetype='text/csv')
    response.headers["Content-Disposition"] = "attachment; filename=historial_filtrado.csv"
    return response

# Resumen de métricas
@app.route('/metrics/summary')
def metrics_summary():
    data = get_metrics()
    historial = data.get("historial", [])

    intents = [item["intent"] for item in historial]
    intent_counts = Counter(intents)
    top_intent = intent_counts.most_common(1)[0] if intent_counts else ("Ninguna", 0)

    daily_counts = {}
    for item in historial:
        date = item["timestamp"][:10]
        daily_counts[date] = daily_counts.get(date, 0) + 1

    return render_template("summary.html", top_intent=top_intent, daily_counts=daily_counts)

# Interfaz web para probar el bot
@app.route('/chatbot')
def chatbot_view():
    return render_template("chatbot.html")

# Procesar mensaje desde el navegador
@app.route('/chatbot/send', methods=['POST'])
def chatbot_send():
    user_input = request.form.get('message')
    intent = detect_intent(user_input)
    response = generate_response(intent)
    log_interaction(intent)
    return render_template("chatbot.html", user_input=user_input, response=response)

# Ejecutar la app
if __name__ == '__main__':
    app.run(debug=True)
