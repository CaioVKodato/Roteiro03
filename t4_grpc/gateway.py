#!/usr/bin/env python3
"""
Gateway REST→gRPC: Servidor Flask que traduz requisições REST em chamadas gRPC.
"""

from flask import Flask, request, jsonify
import grpc
import calculadora_pb2
import calculadora_pb2_grpc

app = Flask(__name__)

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json()
    if not data or 'operacao' not in data or 'a' not in data or 'b' not in data:
        return jsonify({'erro': 'Campos obrigatorios: operacao, a, b'}), 400
    
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = calculadora_pb2_grpc.CalculadoraStub(channel)
        req = calculadora_pb2.RequisicaoCalculo(
            operacao=data['operacao'],
            a=data['a'],
            b=data['b']
        )
        try:
            resp = stub.Calcular(req)
            return jsonify({
                'resultado': resp.resultado,
                'descricao': resp.descricao
            })
        except grpc.RpcError as e:
            if e.code() == grpc.StatusCode.INVALID_ARGUMENT:
                return jsonify({'erro': e.details()}), 400
            else:
                return jsonify({'erro': 'Erro interno'}), 500

if __name__ == "__main__":
    app.run(host='localhost', port=5051, debug=False)