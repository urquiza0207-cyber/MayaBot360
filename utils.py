import json

def detect_intent(message):
    message = message.lower()
    if "retiro" in message or "retirar" in message:
        return "retiro"
    elif "promoción" in message or "bono" in message:
        return "promociones"
    elif "horario" in message or "hora" in message:
        return "horarios"
    else:
        return "default"

def generate_response(intent):
    with open("intents.json", "r", encoding="utf-8") as f:
        responses = json.load(f)
    return responses.get(intent, responses["default"])
