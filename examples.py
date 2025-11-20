"""
Exemplos de uso da API FastAPI IA Demo em Python.
Demonstra diferentes formas de consumir os endpoints.
"""

import requests
import json

# URL base da API
BASE_URL = "http://localhost:8000"


def exemplo_chat_openai():
    """Exemplo de chat completion com OpenAI"""
    print("=" * 50)
    print("Exemplo: Chat com OpenAI")
    print("=" * 50)
    
    url = f"{BASE_URL}/openai/chat"
    payload = {
        "messages": [
            {
                "role": "system",
                "content": "Você é um especialista em engenharia de dados."
            },
            {
                "role": "user",
                "content": "Explique o que é um Data Lake em 3 frases."
            }
        ],
        "temperature": 0.7,
        "max_tokens": 200
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nResposta: {data['content']}")
        print(f"\nModelo: {data['model']}")
        print(f"Tokens usados: {data['usage']['total_tokens']}")
    else:
        print(f"Erro: {response.status_code}")
        print(response.text)


def exemplo_chat_groq():
    """Exemplo de chat completion com Groq"""
    print("\n" + "=" * 50)
    print("Exemplo: Chat com Groq")
    print("=" * 50)
    
    url = f"{BASE_URL}/groq/chat"
    payload = {
        "messages": [
            {
                "role": "user",
                "content": "Liste 3 vantagens do Apache Spark."
            }
        ],
        "model": "llama-3.1-70b-versatile",
        "temperature": 0.7,
        "max_tokens": 300
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nResposta: {data['content']}")
        print(f"\nModelo: {data['model']}")
        print(f"Provider: {data['provider']}")
    else:
        print(f"Erro: {response.status_code}")
        print(response.text)


def exemplo_embeddings():
    """Exemplo de geração de embeddings"""
    print("\n" + "=" * 50)
    print("Exemplo: Geração de Embeddings")
    print("=" * 50)
    
    url = f"{BASE_URL}/openai/embeddings"
    payload = {
        "text": "FastAPI é um framework moderno e assíncrono para construir APIs em Python."
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nDimensões do vetor: {data['dimensions']}")
        print(f"Primeiros 5 valores: {data['embedding'][:5]}")
        print(f"Últimos 5 valores: {data['embedding'][-5:]}")
    else:
        print(f"Erro: {response.status_code}")
        print(response.text)


def exemplo_chat_unificado():
    """Exemplo do endpoint unificado"""
    print("\n" + "=" * 50)
    print("Exemplo: Endpoint Unificado")
    print("=" * 50)
    
    # Usando OpenAI
    url = f"{BASE_URL}/chat/unified?provider=openai"
    payload = {
        "messages": [
            {
                "role": "user",
                "content": "O que é FastAPI?"
            }
        ],
        "temperature": 0.7
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nProvider: {data['provider']}")
        print(f"Resposta: {data['content'][:100]}...")
    else:
        print(f"Erro: {response.status_code}")


def exemplo_streaming():
    """Exemplo de streaming de respostas"""
    print("\n" + "=" * 50)
    print("Exemplo: Streaming de Respostas")
    print("=" * 50)
    
    url = f"{BASE_URL}/openai/chat/stream"
    payload = {
        "messages": [
            {
                "role": "user",
                "content": "Conte uma história curta sobre IA."
            }
        ],
        "temperature": 0.8,
        "max_tokens": 200
    }
    
    print("\nResposta em streaming:")
    print("-" * 50)
    
    with requests.post(url, json=payload, stream=True) as response:
        for line in response.iter_lines():
            if line:
                line = line.decode('utf-8')
                if line.startswith('data: '):
                    data_str = line[6:]  # Remove 'data: '
                    if data_str == '[DONE]':
                        break
                    try:
                        data = json.loads(data_str)
                        if 'content' in data:
                            print(data['content'], end='', flush=True)
                    except json.JSONDecodeError:
                        pass
    
    print("\n" + "-" * 50)


def exemplo_listar_modelos_groq():
    """Exemplo de listagem de modelos do Groq"""
    print("\n" + "=" * 50)
    print("Exemplo: Modelos Disponíveis no Groq")
    print("=" * 50)
    
    url = f"{BASE_URL}/groq/models"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print("\nModelos disponíveis:")
        for model in data['models']:
            print(f"\n• {model['id']}")
            print(f"  {model['description']}")
            print(f"  Contexto: {model['context_window']}")
    else:
        print(f"Erro: {response.status_code}")


def exemplo_conversa_multiturno():
    """Exemplo de conversa com múltiplas mensagens (contexto)"""
    print("\n" + "=" * 50)
    print("Exemplo: Conversa Multi-turno")
    print("=" * 50)
    
    url = f"{BASE_URL}/openai/chat"
    
    # Histórico da conversa
    messages = [
        {"role": "system", "content": "Você é um assistente especializado em Python."}
    ]
    
    # Primeira pergunta
    messages.append({"role": "user", "content": "O que é FastAPI?"})
    
    response = requests.post(url, json={"messages": messages})
    assistant_response = response.json()['content']
    messages.append({"role": "assistant", "content": assistant_response})
    
    print(f"\nUsuário: O que é FastAPI?")
    print(f"Assistente: {assistant_response[:100]}...")
    
    # Segunda pergunta (usando contexto)
    messages.append({"role": "user", "content": "Quais são suas principais vantagens?"})
    
    response = requests.post(url, json={"messages": messages})
    assistant_response = response.json()['content']
    
    print(f"\nUsuário: Quais são suas principais vantagens?")
    print(f"Assistente: {assistant_response[:100]}...")


def main():
    """Executa todos os exemplos"""
    print("\n🚀 FastAPI IA Demo - Exemplos de Uso em Python\n")
    
    try:
        # Verificar se a API está rodando
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code != 200:
            print("❌ API não está respondendo. Execute: uvicorn app.main:app --reload")
            return
        
        print("✅ API está rodando!\n")
        
        # Executar exemplos
        exemplo_chat_openai()
        exemplo_chat_groq()
        exemplo_embeddings()
        exemplo_chat_unificado()
        exemplo_listar_modelos_groq()
        exemplo_streaming()
        exemplo_conversa_multiturno()
        
        print("\n" + "=" * 50)
        print("✅ Todos os exemplos foram executados!")
        print("=" * 50)
        
    except requests.exceptions.ConnectionError:
        print("❌ Não foi possível conectar à API.")
        print("Certifique-se de que a API está rodando:")
        print("uvicorn app.main:app --reload")
    except Exception as e:
        print(f"❌ Erro: {str(e)}")


if __name__ == "__main__":
    main()
