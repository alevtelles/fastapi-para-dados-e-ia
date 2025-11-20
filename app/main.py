"""
Aplicação principal FastAPI para demonstração de integração com IA.
Inclui endpoints para OpenAI e Groq, além de um endpoint unificado.
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from openai import OpenAI
from groq import Groq
import logging

from app.config import get_settings
from app.routers import openai_router, groq_router
from app.models.schemas import ChatRequest, ChatResponse, ModelProvider

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Criar aplicação FastAPI
app = FastAPI(
    title="FastAPI para Dados e IA",
    description="API demonstrando integrações com OpenAI e Groq para projetos de IA",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS para permitir requisições do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especifique os domínios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(openai_router.router)
app.include_router(groq_router.router)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handler global para exceções não tratadas"""
    logger.error(f"Unhandled error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


@app.get("/")
async def root():
    """Endpoint raiz com informações básicas da API"""
    return {
        "message": "API de IA funcionando!",
        "status": "healthy",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "openai": "/openai",
            "groq": "/groq",
            "unified": "/chat/unified"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint para monitoramento"""
    return {"status": "ok"}


@app.post("/chat/unified", response_model=ChatResponse)
async def unified_chat(
    request: ChatRequest,
    provider: ModelProvider = ModelProvider.OPENAI
):
    """
    Endpoint unificado que permite escolher entre OpenAI e Groq.
    
    Parâmetros:
    - request: Corpo da requisição com mensagens e configurações
    - provider: Provedor a ser usado (openai ou groq)
    
    Exemplo de uso:
    POST /chat/unified?provider=groq
    {
        "messages": [
            {"role": "user", "content": "Explique FastAPI"}
        ]
    }
    """
    try:
        settings = get_settings()
        
        if provider == ModelProvider.OPENAI:
            client = OpenAI(api_key=settings.openai_api_key)
            model = request.model or "gpt-4o-mini"
            logger.info(f"Unified endpoint using OpenAI - model: {model}")
        else:
            client = Groq(api_key=settings.groq_api_key)
            model = request.model or "llama-3.1-70b-versatile"
            logger.info(f"Unified endpoint using Groq - model: {model}")
        
        response = client.chat.completions.create(
            model=model,
            messages=[msg.model_dump() for msg in request.messages],
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            model=response.model,
            provider=provider.value,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        )
    except Exception as e:
        logger.error(f"Unified endpoint error: {str(e)}")
        raise


# Evento de startup
@app.on_event("startup")
async def startup_event():
    """Executado quando a aplicação inicia"""
    logger.info("FastAPI IA Demo started successfully")
    logger.info("Access docs at: http://localhost:8000/docs")


# Evento de shutdown
@app.on_event("shutdown")
async def shutdown_event():
    """Executado quando a aplicação é encerrada"""
    logger.info("FastAPI IA Demo shutting down")
