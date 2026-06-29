from app import db
from datetime import datetime

class Pesan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(121))
    kehadiran = db.Column(db.String(51))
    jumlah = db.Column(db.Integer)
    pesan = db.Column(db.String(511))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    def __repr__(self):
        return f"<Pesan {self.nama}>"