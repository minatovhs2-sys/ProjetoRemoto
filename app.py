
from flask import Flask, request, jsonify
import os
import hmac

app = Flask(__name__)

TOKEN = os.environ.get("DIAGNOSTICO_TOKEN")


@app.get("/")
def inicio():
    return "Painel de diagnostico ativo."


@app.post("/diagnostico")
def receber_diagnostico():

    if not TOKEN:
        return jsonify({"erro": "Servidor nao configurado"}), 503

    autorizacao = request.headers.get("Authorization", "")
    esperado = "Bearer " + TOKEN

    if not hmac.compare_digest(autorizacao, esperado):
        return jsonify({"erro": "Nao autorizado"}), 401

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados invalidos"}), 400

    computador = dados.get("computador")
    ip_local = dados.get("ip_local")
    ip_publico = dados.get("ip_publico")

    if not all(
        isinstance(v, str) and 0 < len(v) <= 100
        for v in (computador, ip_local, ip_publico)
    ):
        return jsonify({"erro": "Campos invalidos"}), 400

    print("\n=== DIAGNOSTICO AUTORIZADO ===")
    print("Computador:", computador)
    print("IP local:", ip_local)
    print("IP publico:", ip_publico)

    return jsonify({"mensagem": "Recebido com sucesso!"}), 200
