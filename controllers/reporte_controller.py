from flask import Blueprint, render_template
from models.transaccion import Transaccion
from models.database import db
from sqlalchemy import func

reporte_blueprint = Blueprint('reporte', __name__)

@reporte_blueprint.route('/analisis')
def dashboard():
    # --- GRÁFICO 1: Ingresos vs Egresos ---
    # Sumamos todos los montos donde el tipo sea 'Ingreso'
    total_ingresos = db.session.query(func.sum(Transaccion.monto)).filter(Transaccion.tipo == 'Ingreso').scalar() or 0
    
    # Sumamos todos los montos donde el tipo sea 'Egreso'
    total_egresos = db.session.query(func.sum(Transaccion.monto)).filter(Transaccion.tipo == 'Egreso').scalar() or 0
    
    # --- GRÁFICO 2: Categorías más usadas ---
    # Contamos cuántas transacciones existen por cada categoría y tomamos las 5 primeras
    top_categorias = db.session.query(
        Transaccion.categoria,
        func.count(Transaccion.id)
    ).group_by(Transaccion.categoria).order_by(func.count(Transaccion.id).desc()).limit(5).all()
    
    # Separamos los nombres y las cantidades para Chart.js
    cat_nombres = [fila[0] for fila in top_categorias]
    cat_cantidades = [fila[1] for fila in top_categorias]
    
    return render_template('reportes.html', 
                           ingresos=total_ingresos, 
                           egresos=total_egresos,
                           cat_nombres=cat_nombres,
                           cat_cantidades=cat_cantidades)