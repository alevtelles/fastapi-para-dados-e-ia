#!/usr/bin/env python3
"""
Script de teste para validar a instalação e configuração da API.
Execute este script após configurar o .env para verificar se tudo está funcionando.
"""

import requests
import json
import sys
from dotenv import load_dotenv
import os

# Carregar variáveis de ambiente
load_dotenv()

BASE_URL = "http://localhost:8000"

def test_health():
    """Testa o endpoint de health check"""
    print("🔍 Testando health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check OK")
            return True
        else:
            print(f"❌ Health check falhou: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Não foi possível conectar à API. Certifique-se de que ela está rodando.")
        print("   Execute: uvicorn app.main:app --reload")
        return False

def test_openai():
    """Testa o endpoint da OpenAI"""
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY não configurada, pulando teste OpenAI")
        return True
    
    print("\n🔍 Testando OpenAI chat...")
    try:
        payload = {
            "messages": [
                {"role": "user", "content": "Responda apenas com 'OK' se você está funcionando."}
            ],
            "temperature": 0.7,
            "max_tokens": 50
        }
        response = requests.post(f"{BASE_URL}/openai/chat", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ OpenAI chat OK - Resposta: {data['content'][:50]}...")
            return True
        else:
            print(f"❌ OpenAI chat falhou: {response.status_code}")
            print(f"   Detalhes: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Erro ao testar OpenAI: {str(e)}")
        return False

def test_groq():
    """Testa o endpoint do Groq"""
    if not os.getenv("GROQ_API_KEY"):
        print("⚠️  GROQ_API_KEY não configurada, pulando teste Groq")
        return True
    
    print("\n🔍 Testando Groq chat...")
    try:
        payload = {
            "messages": [
                {"role": "user", "content": "Responda apenas com 'OK' se você está funcionando."}
            ],
            "temperature": 0.7,
            "max_tokens": 50
        }
        response = requests.post(f"{BASE_URL}/groq/chat", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Groq chat OK - Resposta: {data['content'][:50]}...")
            return True
        else:
            print(f"❌ Groq chat falhou: {response.status_code}")
            print(f"   Detalhes: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Erro ao testar Groq: {str(e)}")
        return False

def test_embeddings():
    """Testa o endpoint de embeddings"""
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY não configurada, pulando teste de embeddings")
        return True
    
    print("\n🔍 Testando OpenAI embeddings...")
    try:
        payload = {
            "text": "FastAPI é incrível"
        }
        response = requests.post(f"{BASE_URL}/openai/embeddings", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Embeddings OK - Dimensões: {data['dimensions']}")
            return True
        else:
            print(f"❌ Embeddings falhou: {response.status_code}")
            print(f"   Detalhes: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Erro ao testar embeddings: {str(e)}")
        return False

def main():
    """Executa todos os testes"""
    print("=" * 50)
    print("🚀 FastAPI IA Demo - Script de Teste")
    print("=" * 50)
    
    results = []
    
    # Executar testes
    results.append(("Health Check", test_health()))
    
    if results[0][1]:  # Se health check passou, continuar
        results.append(("OpenAI Chat", test_openai()))
        results.append(("Groq Chat", test_groq()))
        results.append(("OpenAI Embeddings", test_embeddings()))
    
    # Resumo
    print("\n" + "=" * 50)
    print("📊 Resumo dos Testes")
    print("=" * 50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{test_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n🎉 Todos os testes passaram! Sua API está funcionando perfeitamente.")
        return 0
    else:
        print("\n⚠️  Alguns testes falharam. Verifique as configurações acima.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
