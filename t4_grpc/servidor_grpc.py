#!/usr/bin/env python3
"""
Servidor gRPC para operações de calculadora.
"""

import grpc
from concurrent import futures
import calculadora_pb2
import calculadora_pb2_grpc

class CalculadoraServicer(calculadora_pb2_grpc.CalculadoraServicer):
    def Calcular(self, request, context):
        ops = {
            "soma":          lambda a, b: a + b,
            "subtracao":     lambda a, b: a - b,
            "multiplicacao": lambda a, b: a * b,
            "divisao":       lambda a, b: a / b if b != 0 else None,
        }
        if request.operacao not in ops:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details(f"Operacao desconhecida: '{request.operacao}'")
            return calculadora_pb2.RespostaCalculo()

        resultado = ops[request.operacao](request.a, request.b)
        if resultado is None:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("Divisao por zero nao e permitida")
            return calculadora_pb2.RespostaCalculo()

        descricao = f"{request.a} {request.operacao} {request.b} = {resultado}"
        print(f"[Servidor gRPC] {descricao}")
        return calculadora_pb2.RespostaCalculo(
            resultado=resultado,
            descricao=descricao
        )

    def VerificarSaude(self, request, context):
        return calculadora_pb2.RespostaSaude(status="online", versao="1.0.0")

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    calculadora_pb2_grpc.add_CalculadoraServicer_to_server(CalculadoraServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Servidor gRPC rodando na porta 50051...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()