#!/usr/bin/env python3
"""
Cliente gRPC para testar a calculadora.
"""

import grpc
import calculadora_pb2
import calculadora_pb2_grpc

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = calculadora_pb2_grpc.CalculadoraStub(channel)
        
        print("Testando operações gRPC:")
        
        # Health check
        saude = stub.VerificarSaude(calculadora_pb2.RequisicaoSaude())
        print(f"Status: {saude.status} | Versao: {saude.versao}")
        
        # Operações
        chamadas = [
            ("soma", 10.0, 3.0),
            ("subtracao", 10.0, 3.0),
            ("multiplicacao", 4.0, 7.0),
            ("divisao", 22.0, 7.0),
        ]
        for op, a, b in chamadas:
            req = calculadora_pb2.RequisicaoCalculo(operacao=op, a=a, b=b)
            try:
                resp = stub.Calcular(req)
                print(f"{resp.descricao}")
            except grpc.RpcError as e:
                print(f"Erro gRPC [{e.code()}]: {e.details()}")
        
        # Divisão por zero
        try:
            stub.Calcular(calculadora_pb2.RequisicaoCalculo(
                operacao="divisao", a=10.0, b=0.0
            ))
        except grpc.RpcError as e:
            print(f"Erro: [{e.code()}] {e.details()}")

if __name__ == "__main__":
    run()