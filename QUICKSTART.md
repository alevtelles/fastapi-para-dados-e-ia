# 🚀 Quick Start - FastAPI IA Demo

Guia rápido para colocar a API funcionando em menos de 5 minutos!

## Pré-requisitos

- Python 3.10 ou superior
- Chaves de API da OpenAI e/ou Groq

## Instalação Rápida

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/fastapi-ia-demo.git
cd fastapi-ia-demo
```

### 2. Configure o ambiente

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# No Linux/Mac:
source venv/bin/activate
# No Windows:
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar o arquivo .env e adicionar suas chaves
# Use seu editor favorito (nano, vim, vscode, etc)
nano .env
```

No arquivo `.env`, adicione:

```env
OPENAI_API_KEY=sk-proj-...  # Sua chave da OpenAI
GROQ_API_KEY=gsk_...         # Sua chave do Groq
```

**Onde conseguir as chaves:**
- OpenAI: https://platform.openai.com/api-keys
- Groq: https://console.groq.com/keys

### 4. Execute a API

```bash
uvicorn app.main:app --reload
```

Pronto! 🎉 Sua API está rodando em:
- **API**: http://localhost:8000
- **Documentação**: http://localhost:8000/docs

## Primeiros Testes

### Usando o Navegador

Acesse http://localhost:8000/docs e teste diretamente na interface interativa!

### Usando curl

```bash
# Testar health check
curl http://localhost:8000/health

# Testar chat com OpenAI
curl -X POST http://localhost:8000/openai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Olá! Como você está?"}
    ]
  }'
```

### Usando Python

```bash
# Executar script de exemplos
python examples.py
```

## Próximos Passos

1. Explore a documentação interativa em `/docs`
2. Leia o README completo para entender todos os endpoints
3. Teste diferentes modelos e parâmetros
4. Integre com seu projeto!

## Problemas Comuns

### Erro de conexão com a API

**Problema**: `Connection refused` ou API não responde

**Solução**: Certifique-se de que a API está rodando:
```bash
uvicorn app.main:app --reload
```

### Erro de autenticação OpenAI/Groq

**Problema**: `401 Unauthorized`

**Solução**: Verifique se suas chaves de API estão corretas no arquivo `.env`

### Erro de módulo não encontrado

**Problema**: `ModuleNotFoundError`

**Solução**: Instale as dependências:
```bash
pip install -r requirements.txt
```

## Precisa de Ajuda?

- Leia o [README completo](README.md)
- Consulte a [documentação](http://localhost:8000/docs)
- Abra uma [issue no GitHub](https://github.com/seu-usuario/fastapi-ia-demo/issues)

---

**Dica**: Execute `python test_api.py` para validar se tudo está configurado corretamente!
