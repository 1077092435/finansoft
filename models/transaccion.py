from .database import db
from datetime import datetime
import uuid

class Transaccion(db.Model):
    __tablename__ = 'transacciones'
    
    id = db.Column(db.String(10), primary_key=True)
    tipo = db.Column(db.String(20), nullable=False) # Ingreso o Egreso
    monto = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.String(200))
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    
    def __init__(self, tipo, monto, categoria, descripcion, fecha):
        self.id = f"TRX-{uuid.uuid4().hex[:5].upper()}"
        self.tipo = tipo
        self.monto = float(monto)
        self.categoria = categoria
        self.descripcion = descripcion
        # Convertir el string de fecha a objeto fecha si es necesario
        if isinstance(fecha, str):
            self.fecha = datetime.strptime(fecha, '%Y-%m-%d').date()
        else:
            self.fecha = fecha