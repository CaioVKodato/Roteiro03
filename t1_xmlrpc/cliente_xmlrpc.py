#!/usr/bin/env python3
"""
Cliente XML-RPC para testar as operações da calculadora.
"""

import xmlrpc.client

def main():
    server = xmlrpc.client.ServerProxy("http://localhost:8000")
    
    print("Testando operações XML-RPC:")
    try:
        print(f"add(5, 3) = {server.add(5, 3)}")
        print(f"subtract(10, 4) = {server.subtract(10, 4)}")
        print(f"multiply(6, 7) = {server.multiply(6, 7)}")
        print(f"divide(20, 5) = {server.divide(20, 5)}")
        print(f"divide(10, 0) = {server.divide(10, 0)}")  # Deve levantar erro
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    main()