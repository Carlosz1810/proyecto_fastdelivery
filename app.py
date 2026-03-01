from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

# ============================
# CONEXIÓN A BASE DE DATOS
# ============================

def conectar_db():
    conexion = sqlite3.connect("inventario.db")
    conexion.row_factory = sqlite3.Row
    return conexion


def crear_tabla():
    conexion = conectar_db()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

crear_tabla()

# ============================
# CLASE PRODUCTO (POO)
# ============================

class Producto:
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    def actualizar_cantidad(self, nueva_cantidad):
        self.cantidad = nueva_cantidad


# ============================
# CLASE INVENTARIO (COLECCIÓN)
# ============================

class Inventario:
    def __init__(self):
        self.productos = {}  # Diccionario {id: producto}

    def cargar_productos(self):
        conexion = conectar_db()
        datos = conexion.execute("SELECT * FROM productos").fetchall()
        conexion.close()

        for fila in datos:
            producto = Producto(
                fila["id"],
                fila["nombre"],
                fila["cantidad"],
                fila["precio"]
            )
            self.productos[fila["id"]] = producto

    def obtener_todos(self):
        return self.productos.values()


# ============================
# RUTAS ORIGINALES (SEMANA 9 Y 10)
# ============================

@app.route('/')
def inicio():
    return render_template('inicio.html')


@app.route('/pedido/<cliente>')
def pedido(cliente):
    return render_template('entrega.html', cliente=cliente)


@app.route('/nosotros')
def nosotros():
    return render_template('acerca.html')


# ============================
# NUEVAS RUTAS INVENTARIO (CRUD)
# ============================

@app.route('/inventario')
def inventario():
    inventario = Inventario()
    inventario.cargar_productos()
    return render_template('inventario.html', productos=inventario.obtener_todos())


@app.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form['nombre']
    cantidad = request.form['cantidad']
    precio = request.form['precio']

    conexion = conectar_db()
    conexion.execute(
        "INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)",
        (nombre, cantidad, precio)
    )
    conexion.commit()
    conexion.close()

    return redirect(url_for('inventario'))


@app.route('/eliminar/<int:id>')
def eliminar(id):
    conexion = conectar_db()
    conexion.execute("DELETE FROM productos WHERE id = ?", (id,))
    conexion.commit()
    conexion.close()

    return redirect(url_for('inventario'))


# ============================
# EJECUCIÓN (IMPORTANTE PARA RENDER)
# ============================

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)