from .database import db
import uuid

class Categoria(db.Model):
    __tablename__ = 'categorias'
    
    id = db.Column(db.String(10), primary_key=True)
    nombre = db.Column(db.String(50), nullable=False, unique=True)
    
    def __init__(self, nombre):
        # Genera un ID tipo CAT-A1B2C
        self.id = f"CAT-{uuid.uuid4().hex[:5].upper()}"
        self.nombre = nombre