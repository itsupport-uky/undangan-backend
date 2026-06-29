from app import app, db
from app.models import Pesan
from flask import jsonify, request

@app.route("/")
def index():
    return "<h1>Api only</h1>"


@app.route("/add-pesan", methods=["GET", "POST"])
def add_pesan():
    data = request.get_json()
    pesan = Pesan(nama=data['name'], kehadiran=data['attendance'], jumlah=data['guestCount'], pesan=data['message'])
    try:
        db.session.add(pesan)
        db.session.commit()
    except:
        db.session.rollback()
    return jsonify({
        "success": True,
        "message": "Pesan berhasil disimpan"
    }), 201

'''
[
  {
    "id": 1,
    "nama": "Budi",
    "kehadiran": "Hadir",
    "jumlah": 2,
    "pesan": "Selamat menempuh hidup baru",
    "date": "2026-06-30T20:00:00"
  }
]
'''

@app.route("/get-pesan", methods=["GET"])
def get_pesan():
    data = Pesan.query.all()
    pesan = []
    for isi in data:
        pesan.append({'id':isi.id, 'nama':isi.nama, 'kehadiran': isi.kehadiran, 'jumlah': isi.jumlah, 'pesan': isi.pesan, 'date': isi.date})

    # print(pesan)
    # print(data)
    return jsonify({"message":"ok", "data": pesan}), 201