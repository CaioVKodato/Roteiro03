#!/usr/bin/env python3
"""
Cliente REST para testar a API Flask.
"""

import requests

def main():
    base_url = "http://localhost:5000"
    
    print("Testando operações REST:")
    try:
        # Add
        response = requests.post(f"{base_url}/add", json={"x": 5, "y": 3})
        print(f"POST /add {{'x':5, 'y':3}} -> {response.json()}")
        
        # Subtract
        response = requests.post(f"{base_url}/subtract", json={"x": 10, "y": 4})
        print(f"POST /subtract {{'x':10, 'y':4}} -> {response.json()}")
        
        # Multiply
        response = requests.post(f"{base_url}/multiply", json={"x": 6, "y": 7})
        print(f"POST /multiply {{'x':6, 'y':7}} -> {response.json()}")
        
        # Divide
        response = requests.post(f"{base_url}/divide", json={"x": 20, "y": 5})
        print(f"POST /divide {{'x':20, 'y':5}} -> {response.json()}")
        
        # Divide by zero
        response = requests.post(f"{base_url}/divide", json={"x": 10, "y": 0})
        print(f"POST /divide {{'x':10, 'y':0}} -> {response.json()}")
        
    except requests.exceptions.RequestException as e:
        print(f"Erro de requisição: {e}")

if __name__ == "__main__":
    main()