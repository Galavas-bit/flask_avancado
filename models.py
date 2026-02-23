from app import db

class Pokemon(db.Model):
    id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    nome = db.Column(db.String(50), nullable = False)
    tipo1 = db.Column(db.String(40), nullable = False)
    tipo2 = db.Column(db.String(40), nullable = False)

    def __repr__(self):
        return '<Name %r>' % self.name
    
class Usuarios(db.Model):
    nick = db.Column(db.String(50), primary_key = True,) 
    nome = db.Column(db.String(50), nullable = False)
    senha = db.Column(db.String(100), nullable = False)

    def __repr__(self):
        return '<Name %r>' % self.name