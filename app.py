from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/pedido/<cliente>')
def pedido(cliente):
    return render_template('entrega.html', cliente=cliente)

@app.route('/nosotros')
def nosotros():
    return render_template('acerca.html')

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)