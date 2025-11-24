from flask import Blueprint, Response, request
from models.models import db, Disciplina
from sqlalchemy import text
import json

app = Blueprint('disciplina', __name__)

@app.route("/")
def index():
    rows = db.session.execute(text("select id, UPPER(nome) from disciplina")).fetchall()
    result = [dict(r._mapping) for r in rows]
    return Response(
        response=json.dumps(result),
        status=200,
        content_type='application/json'
    )

@app.route('/view/<int:id>', methods=['GET'])
def view(id):
    row = db.session.execute(text("SELECT * FROM disciplina WHERE id = :id"), {"id": id}).fetchone()
    return Response(
        response=json.dumps(dict(row._mapping)),
        status=200,
        content_type='application/json'
    )

@app.route('/add', methods=['POST'])
def add():
    data = request.get_json()
    nome = data.get('nome')

    if not nome:
        return Response(
            response=json.dumps({'error': 'nome e idade são obrigatórios'}),
            status=400,
            content_type='application/json'
        )

    disciplina = Disciplina(nome=nome)
    db.session.add(disciplina)
    db.session.commit()

    return Response(
        response=json.dumps({'status': 'success', 'data': disciplina.to_dict()}),
        status=200,
        content_type='application/json'
    )

@app.route('/edit/<int:id>', methods=['PUT', 'POST'])
def edit(id):
    disciplina = Disciplina.query.get(id)
    data = request.get_json()
    nome = data.get('nome')
    disciplina.nome = nome
    db.session.commit()

    return Response(
        response=json.dumps({'status': 'success', 'data': disciplina.to_dict()}),
        status=200,
        content_type='application/json'
    )

@app.route('/delete/<int:id>', methods=['GET', 'DELETE'])
def delete(id):
    disciplina = Disciplina.query.get(id)
    data = request.get_json()
    nome = data.get('nome')
    idade = data.get('idade')
    db.session.delete(disciplina)
    db.session.commit()
    
    return Response(
        response=json.dumps({'status': 'success', 'data': disciplina.to_dict()}),
        status=200,
        content_type='application/json'
    )
