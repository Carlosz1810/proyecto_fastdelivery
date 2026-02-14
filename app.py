from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Bienvenido a FastDelivery – Sistema de Pedidos y Entregas a Domicilio"

@app.route('/pedido/<cliente>')
def pedido(cliente):
    return f"Pedido registrado para {cliente}. Su entrega está en camino."

@app.route('/nosotros')
def nosotros():
    return "FastDelivery ofrece servicio rápido y seguro de entrega a domicilio."

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
