#!/usr/bin/env python3
"""
Servidor REST com Flask para operações de calculadora.
Usa JSON para requisições e respostas.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/add', methods=['POST'])
def add():
    data = request.get_json()
    if not data or 'x' not in data or 'y' not in data:
        return jsonify({'error': 'Dados inválidos'}), 400
    result = data['x'] + data['y']
    return jsonify({'result': result})

@app.route('/subtract', methods=['POST'])
def subtract():
    data = request.get_json()
    if not data or 'x' not in data or 'y' not in data:
        return jsonify({'error': 'Dados inválidos'}), 400
    result = data['x'] - data['y']
    return jsonify({'result': result})

@app.route('/multiply', methods=['POST'])
def multiply():
    data = request.get_json()
    if not data or 'x' not in data or 'y' not in data:
        return jsonify({'error': 'Dados inválidos'}), 400
    result = data['x'] * data['y']
    return jsonify({'result': result})

@app.route('/divide', methods=['POST'])
def divide():
    data = request.get_json()
    if not data or 'x' not in data or 'y' not in data:
        return jsonify({'error': 'Dados inválidos'}), 400
    if data['y'] == 0:
        return jsonify({'error': 'Divisão por zero'}), 400
    result = data['x'] / data['y']
    return jsonify({'result': result})

if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)