from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.categoria import Categoria
from models.database import db

categoria_blueprint = Blueprint('categoria', __name__)

# RUTA 1: Listar (Tabla principal)
@categoria_blueprint.route('/categorias')
def listar():
    categorias = Categoria.query.all()
    return render_template('categorias.html', categorias=categorias)

# RUTA 2: Registrar (Formulario vacío)
@categoria_blueprint.route('/registrarCategoria', methods=['GET', 'POST'])
def registrar():
    if request.method == 'POST':
        nombre = request.form['nombre']
        
        try:
            nueva_categoria = Categoria(nombre=nombre)
            db.session.add(nueva_categoria)
            db.session.commit()
            flash('Categoría registrada con éxito', 'success')
            return redirect(url_for('categoria.listar'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'error')
            
    return render_template('registroCategoria.html')

# RUTA 3: Editar (Carga datos existentes)
@categoria_blueprint.route('/editar/<string:id>', methods=['GET', 'POST'])
def editar(id):
    categoria = Categoria.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            categoria.nombre = request.form['nombre']
            db.session.commit()
            flash('Categoría actualizada con éxito', 'success')
            return redirect(url_for('categoria.listar'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar: {str(e)}', 'error')
            
    # Renderiza el mismo form pero pasándole el objeto 'categoria'
    return render_template('registroCategoria.html', categoria=categoria)

# RUTA 4: Eliminar
@categoria_blueprint.route('/eliminar/<string:id>')
def eliminar(id):
    categoria = Categoria.query.get_or_404(id)
    try:
        db.session.delete(categoria)
        db.session.commit()
        flash('Categoría eliminada con éxito', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar: {str(e)}', 'error')
    
    return redirect(url_for('categoria.listar'))