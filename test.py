import requests

mensaje = {"message": "¿Cuáles son los métodos de retiro?"}
respuesta = requests.post("http://127.0.0.1:5000/chat", json=mensaje)

print("Código de estado:", respuesta.status_code)
print("Texto recibido:", respuesta.text)
