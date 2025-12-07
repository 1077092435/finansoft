from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.transaccion import Transaccion
from models.categoria import Categoria
from models.database import db

transaccion_blueprint = Blueprint('transaccion', __name__)

# RUTA 1: Listar (La nueva pantalla principal de transacciones)
@transaccion_blueprint.route('/listar')
def listar():
    transacciones = Transaccion.query.order_by(Transaccion.fecha.desc()).all()
    return render_template('transacciones.html', transacciones=transacciones)

# RUTA 2: Registrar (Formulario vacío)
@transaccion_blueprint.route('/registrarTransaccion', methods=['GET', 'POST'])
def registrar():
    if request.method == 'POST':
        try:
            nueva_transaccion = Transaccion(
                tipo=request.form['tipo'],
                monto=request.form['monto'],
                categoria=request.form['categoria'],
                descripcion=request.form['descripcion'],
                fecha=request.form['fecha']
            )
            db.session.add(nueva_transaccion)
            db.session.commit()
            flash('Transacción registrada con éxito', 'success')
            return redirect(url_for('transaccion.listar'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al registrar: {str(e)}', 'error')
    
    # Obtenemos categorías para el select
    categorias = Categoria.query.all()
    return render_template('registroTransaccion.html', categorias=categorias)

# RUTA 3: Editar (Formulario con datos cargados)
@transaccion_blueprint.route('/editar/<string:id>', methods=['GET', 'POST'])
def editar(id):
    transaccion = Transaccion.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            transaccion.tipo = request.form['tipo']
            transaccion.monto = float(request.form['monto'])
            transaccion.categoria = request.form['categoria']
            transaccion.descripcion = request.form['descripcion']
            # La fecha viene como string del form, hay que procesarla si tu modelo lo requiere
            # pero SQLAlchemy suele manejar strings ISO (YYYY-MM-DD) bien en updates.
            from datetime import datetime
            transaccion.fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d').date()
            
            db.session.commit()
            flash('Transacción actualizada', 'success')
            return redirect(url_for('transaccion.listar'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar: {str(e)}', 'error')

    categorias = Categoria.query.all()
    # Reutilizamos el mismo formulario, pero pasamos el objeto 'transaccion'
    return render_template('registroTransaccion.html', categorias=categorias, transaccion=transaccion)

# RUTA 4: Eliminar
@transaccion_blueprint.route('/eliminar/<string:id>')
def eliminar(id):
    transaccion = Transaccion.query.get_or_404(id)
    try:
        db.session.delete(transaccion)
        db.session.commit()
        flash('Transacción eliminada', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar: {str(e)}', 'error')
    
    return redirect(url_for('transaccion.listar'))