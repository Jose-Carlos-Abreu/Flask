# Aula 15 - REST API parte 1

from flask import Flask, render_template, request, url_for, redirect, Response
from models import db, Estudante
from sqlalchemy import text
import json

app = Flask(__name__, template_folder='templates')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///estudantes.sqlite3'

@app.route("/")
def index():
    # estudantes = Estudante.query.all()
    # result = [e.to_dict() for e in estudantes]
    rows = db.session.execute(text("select id, UPPER(nome), idade from estudante")).fetchall()
    result = [dict(r._mapping) for r in rows]
    return Response(
        response=json.dumps(result),
        status=200,
        content_type='application/json'
    )

@app.route('/view/<int:id>', methods=['GET'])
def view(id):
    row = db.session.execute(text("SELECT * FROM estudante WHERE id = :id"), {"id": id}).fetchone()
    return Response(
        response=json.dumps(dict(row._mapping)),
        status=200,
        content_type='application/json'
    )

@app.route('/add', methods=['POST'])
def add():
    data = request.get_json()
    nome = data.get('nome')
    idade = data.get('idade')

    if not nome or not idade:
        return Response(
            response=json.dumps({'error': 'nome e idade são obrigatórios'}),
            status=400,
            content_type='application/json'
        )

    estudante = Estudante(nome=nome, idade=idade)
    db.session.add(estudante)
    db.session.commit()

    return Response(
        response=json.dumps({'status': 'success', 'data': estudante.to_dict()}),
        status=200,
        content_type='application/json'
    )

@app.route('/edit/<int:id>', methods=['PUT', 'POST'])
def edit(id):
    estudante = Estudante.query.get(id)
    data = request.get_json()
    nome = data.get('nome')
    idade = data.get('idade')
    estudante.nome = nome
    estudante.idade = idade
    db.session.commit()

    return Response(
        response=json.dumps({'status': 'success', 'data': estudante.to_dict()}),
        status=200,
        content_type='application/json'
    )

@app.route('/delete/<int:id>', methods=['GET', 'DELETE'])
def delete(id):
    estudante = Estudante.query.get(id)
    data = request.get_json()
    nome = data.get('nome')
    idade = data.get('idade')
    db.session.delete(estudante)
    db.session.commit()
    
    return Response(
        response=json.dumps({'status': 'success', 'data': estudante.to_dict()}),
        status=200,
        content_type='application/json'
    )

if __name__ == '__main__':
    db.init_app(app=app)
    with app.test_request_context():
        db.create_all()
    app.run(debug=True)
