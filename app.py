from flask import Flask, render_template, request, redirect, url_for, flash
from models.database import db
from controllers.categoria_controller import categoria_blueprint
from controllers.transaccion_controller import transaccion_blueprint
from controllers.reporte_controller import reporte_blueprint


app = Flask(__name__)
app.config.from_pyfile('config.py')


app.register_blueprint(categoria_blueprint, url_prefix='/categorias')
app.register_blueprint(transaccion_blueprint, url_prefix='/transacciones')
app.register_blueprint(reporte_blueprint, url_prefix='/reportes')

# Configurar base de datos
db.init_app(app)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/index')
def index():
    return render_template('index.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Crear tablas si no existen
    app.run(debug=True)