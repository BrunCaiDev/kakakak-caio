from flask import Flask, jsonify, request

app = Flask(__name__)

# dados fictícios para nossa API
carros = [
    {"id": 1, "Nome": "gás hélio", "Idade": "38 de prisão"},
    {"id": 2, "Nome": "Caiox", "Idade": "18"}
]

# rota inicial
@app.route("/")
def home():
    return "🚀 API de alunos funcionando!"



@app.route("/alunos", methods=["GET"])
def listar_carros():
    return jsonify(carros)