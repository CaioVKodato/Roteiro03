#!/usr/bin/env python3
"""
Análise comparativa dos paradigmas de comunicação RPC, REST e gRPC.
Executa testes básicos e compara aspectos técnicos.
"""

import time
import subprocess
import sys
import os

def run_command(cmd, cwd=None):
    """Executa um comando e retorna o output."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=cwd, timeout=10)
        return result.stdout.strip(), result.stderr.strip()
    except subprocess.TimeoutExpired:
        return "", "Timeout"
    except Exception as e:
        return "", str(e)

def test_xmlrpc():
    """Testa XML-RPC."""
    print("Testando XML-RPC...")
    # Assumindo que o servidor está rodando
    stdout, stderr = run_command("python cliente_xmlrpc.py", cwd="t1_xmlrpc")
    return stdout, stderr

def test_stub_manual():
    """Testa stub manual."""
    print("Testando Stub Manual...")
    stdout, stderr = run_command("python stub_manual.py", cwd="t2_stub_manual")
    return stdout, stderr

def test_rest():
    """Testa REST."""
    print("Testando REST...")
    stdout, stderr = run_command("python cliente_rest.py", cwd="t3_rest")
    return stdout, stderr

def test_grpc():
    """Testa gRPC."""
    print("Testando gRPC...")
    stdout, stderr = run_command("python cliente_grpc.py", cwd="t4_grpc")
    return stdout, stderr

def main():
    print("=== Análise Comparativa: RPC, REST e gRPC ===\n")
    
    # Nota: Para testes reais, os servidores precisam estar rodando em background
    # Aqui faremos uma análise teórica baseada no código
    
    print("1. XML-RPC:")
    print("   - Protocolo: HTTP + XML")
    print("   - Serialização: XML")
    print("   - Contrato: Fraco (tipos dinâmicos)")
    print("   - Vantagens: Simples, biblioteca padrão Python")
    print("   - Desvantagens: Verbose, sem tipagem forte")
    print()
    
    print("2. Stub Manual:")
    print("   - Protocolo: TCP sockets")
    print("   - Serialização: String manual")
    print("   - Contrato: Nenhum (manual)")
    print("   - Vantagens: Controle total")
    print("   - Desvantagens: Propenso a erros, não reutilizável")
    print()
    
    print("3. REST:")
    print("   - Protocolo: HTTP")
    print("   - Serialização: JSON")
    print("   - Contrato: Semântico (verbos HTTP)")
    print("   - Vantagens: Stateless, cacheável, escalável")
    print("   - Desvantagens: Overhead HTTP, sem contrato forte")
    print()
    
    print("4. gRPC:")
    print("   - Protocolo: HTTP/2")
    print("   - Serialização: Protocol Buffers")
    print("   - Contrato: Forte (proto files)")
    print("   - Vantagens: Eficiente, tipado, streaming")
    print("   - Desvantagens: Complexo, requer geração de código")
    print()
    
    print("Comparação por Critérios:")
    print("| Critério       | XML-RPC | Stub Manual | REST   | gRPC   |")
    print("|----------------|---------|-------------|--------|--------|")
    print("| Protocolo      | HTTP    | TCP         | HTTP   | HTTP/2 |")
    print("| Serialização   | XML     | String      | JSON   | PB     |")
    print("| Contrato       | Fraco   | Nenhum      | Médio  | Forte  |")
    print("| Eficiência     | Baixa   | Alta        | Média  | Alta   |")
    print("| Complexidade   | Baixa   | Alta        | Baixa  | Alta   |")
    print("| Casos de Uso   | Simples | Custom      | Web    | Microserviços |")
    print()
    
    print("Conclusão:")
    print("- XML-RPC: Bom para protótipos rápidos com Python.")
    print("- Stub Manual: Ilustra conceitos fundamentais, não para produção.")
    print("- REST: Padrão web, bom para APIs públicas.")
    print("- gRPC: Melhor para comunicação interna eficiente e tipada.")

if __name__ == "__main__":
    main()