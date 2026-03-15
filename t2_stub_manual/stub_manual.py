#!/usr/bin/env python3
"""
Implementação manual de stub e skeleton para RPC.
Cliente envia comando como string, servidor processa e responde.
"""

import socket
import threading
import time

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Divisão por zero")
    return x / y

# Skeleton (servidor)
def handle_client(conn):
    with conn:
        data = conn.recv(1024).decode()
        if not data:
            return
        parts = data.strip().split()
        if len(parts) != 3:
            conn.sendall(b"Erro: formato invalido")
            return
        op, x_str, y_str = parts
        try:
            x = float(x_str)
            y = float(y_str)
            if op == "add":
                result = add(x, y)
            elif op == "subtract":
                result = subtract(x, y)
            elif op == "multiply":
                result = multiply(x, y)
            elif op == "divide":
                result = divide(x, y)
            else:
                result = "Erro: operacao desconhecida"
        except ValueError as e:
            result = f"Erro: {e}"
        except Exception as e:
            result = f"Erro: {e}"
        conn.sendall(str(result).encode())

def servidor_stub_manual():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 8001))
    server.listen(5)
    print("Servidor stub manual rodando na porta 8001...")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn,)).start()

# Stub (cliente)
def cliente_stub_manual():
    # Testes
    operations = [
        "add 5 3",
        "subtract 10 4",
        "multiply 6 7",
        "divide 20 5",
        "divide 10 0"
    ]
    
    for op in operations:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(("localhost", 8001))
        client.sendall(op.encode())
        response = client.recv(1024).decode()
        print(f"{op} -> {response}")
        client.close()
        time.sleep(0.1)  # Pequena pausa

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "server":
        servidor_stub_manual()
    else:
        cliente_stub_manual()