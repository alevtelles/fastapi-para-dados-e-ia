# 📦 FastAPI IA Demo - Repositório Completo

## ✅ Projeto Criado com Sucesso!

Este repositório contém um projeto **pronto para uso** com toda a estrutura do artigo "FastAPI para Dados e IA" funcionando.

## 📂 Estrutura Completa do Projeto

```
fastapi-ia-demo/
├── app/                          # Código da aplicação
│   ├── __init__.py
│   ├── main.py                   # Aplicação principal FastAPI
│   ├── config.py                 # Configurações e variáveis de ambiente
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py            # Schemas Pydantic para validação
│   └── routers/
│       ├── __init__.py
│       ├── openai_router.py      # Endpoints OpenAI (chat, embeddings, streaming)
│       └── groq_router.py        # Endpoints Groq (chat, modelos)
│
├── .env.example                  # Template de variáveis de ambiente
├── .gitignore                    # Arquivos ignorados pelo Git
├── CONTRIBUTING.md               # Guia de contribuição
├── Dockerfile                    # Container Docker
├── docker-compose.yml            # Orquestração Docker
├── LICENSE                       # Licença MIT
├── Procfile                      # Deploy em Heroku/Render
├── QUICKSTART.md                 # Guia de início rápido
├── README.md                     # Documentação completa
├── examples.py                   # Exemplos de uso em Python
├── requirements.txt              # Dependências do projeto
└── test_api.py                   # Script de testes
```

## 🎯 Funcionalidades Implementadas

### ✅ Endpoints OpenAI
- `POST /openai/chat` - Chat completion padrão
- `POST /openai/chat/stream` - Chat com streaming em tempo real
- `POST /openai/embeddings` - Geração de embeddings

### ✅ Endpoints Groq
- `POST /groq/chat` - Chat com modelos ultrarrápidos
- `GET /groq/models` - Lista modelos disponíveis

### ✅ Endpoint Unificado
- `POST /chat/unified?provider=openai|groq` - Escolha o provedor dinamicamente

### ✅ Funcionalidades Extras
- Validação automática com Pydantic
- Documentação interativa (Swagger UI)
- Logging estruturado
- CORS configurado
- Rate limiting preparado
- Health check endpoint
- Tratamento global de erros

## 🚀 Como Usar

### Opção 1: Instalação Local

```bash
# 1. Entre no diretório
cd fastapi-ia-demo

# 2. Crie ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 3. Instale dependências
pip install -r requirements.txt

# 4. Configure variáveis de ambiente
cp .env.example .env
# Edite .env com suas chaves de API

# 5. Execute a aplicação
uvicorn app.main:app --reload

# 6. Acesse
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

### Opção 2: Docker

```bash
# Construir e executar
docker-compose up --build

# Ou usando Docker diretamente
docker build -t fastapi-ia-demo .
docker run -p 8000:8000 --env-file .env fastapi-ia-demo
```

## 🧪 Testando

```bash
# Script de teste automatizado
python test_api.py

# Exemplos práticos em Python
python examples.py

# Ou use a documentação interativa
# http://localhost:8000/docs
```

## 📝 Arquivos Importantes

### Configuração
- **`.env.example`**: Template para suas chaves de API
- **`requirements.txt`**: Todas as dependências necessárias
- **`app/config.py`**: Gerenciamento de configurações

### Código Principal
- **`app/main.py`**: Aplicação FastAPI com todos os endpoints
- **`app/models/schemas.py`**: Modelos de dados com validação
- **`app/routers/openai_router.py`**: Integração completa com OpenAI
- **`app/routers/groq_router.py`**: Integração completa com Groq

### Documentação
- **`README.md`**: Documentação completa e detalhada
- **`QUICKSTART.md`**: Guia de início rápido (5 minutos)
- **`CONTRIBUTING.md`**: Como contribuir com o projeto

### Utilitários
- **`test_api.py`**: Script para testar todos os endpoints
- **`examples.py`**: Exemplos práticos de uso
- **`Dockerfile`**: Containerização da aplicação
- **`docker-compose.yml`**: Orquestração simplificada

## 🔑 Obtendo Chaves de API

### OpenAI
1. Acesse: https://platform.openai.com/api-keys
2. Clique em "Create new secret key"
3. Copie a chave (começa com `sk-proj-`)

### Groq
1. Acesse: https://console.groq.com/keys
2. Clique em "Create API Key"
3. Copie a chave (começa com `gsk_`)

## 📚 Modelos Disponíveis

### OpenAI
- `gpt-4o-mini` - Rápido e econômico (padrão)
- `gpt-4o` - Mais capaz
- `gpt-4-turbo` - Custo-benefício
- `text-embedding-3-small` - Embeddings

### Groq
- `llama-3.1-70b-versatile` - Melhor equilíbrio (padrão)
- `llama-3.1-8b-instant` - Extremamente rápido
- `mixtral-8x7b-32768` - Contexto longo
- `gemma2-9b-it` - Modelo do Google

## 🎓 Recursos de Aprendizado

Este projeto é baseado no artigo completo disponível em:
- **Blog**: https://www.alexsander.app.br
- **LinkedIn**: https://www.linkedin.com/in/alexsander-valente

O artigo cobre:
- Instalação e configuração do FastAPI
- Integração com APIs de IA
- Boas práticas de desenvolvimento
- Deploy em produção
- Exemplos práticos e casos de uso

## 🤝 Contribuindo

Contribuições são muito bem-vindas! Veja `CONTRIBUTING.md` para diretrizes.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para detalhes.

## 👤 Autor

**Alexsander Valente**
- Blog: [alexsander.app.br](https://www.alexsander.app.br)
- LinkedIn: [linkedin.com/in/alexsander-valente](https://www.linkedin.com/in/alexsander-valente)
- Especialista em Data Engineering e AI

## 🌟 Próximos Passos

1. ✅ Baixe/clone o repositório
2. ✅ Configure as variáveis de ambiente
3. ✅ Execute e teste a aplicação
4. ✅ Leia o README completo
5. ✅ Explore os exemplos práticos
6. ✅ Adapte para seu projeto!

---

**Dica**: Comece pelo `QUICKSTART.md` para estar rodando em menos de 5 minutos! 🚀

**Dúvidas?** Abra uma issue ou entre em contato via LinkedIn.

---

**Status do Projeto**: ✅ Pronto para Produção
**Última Atualização**: Novembro 2024
**Versão**: 1.0.0
