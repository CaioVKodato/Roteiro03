#!/usr/bin/env python3
"""
Servidor XML-RPC para operações básicas de calculadora.
"""

from xmlrpc.server import SimpleXMLRPCServer

def add(x, y):
    """Retorna a soma de x e y."""
    return x + y

def subtract(x, y):
    """Retorna a subtração de x por y."""
    return x - y

def multiply(x, y):
    """Retorna a multiplicação de x por y."""
    return x * y

def divide(x, y):
    """Retorna a divisão de x por y. Levanta ZeroDivisionError se y == 0."""
    if y == 0:
        raise ValueError("Divisão por zero")
    return x / y

if __name__ == "__main__":
    server = SimpleXMLRPCServer(("localhost", 8000), allow_none=True)
    server.register_function(add, "add")
    server.register_function(subtract, "subtract")
    server.register_function(multiply, "multiply")
    server.register_function(divide, "divide")
    print("Servidor XML-RPC rodando na porta 8000...")
    server.serve_forever()