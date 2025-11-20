"""
Router para integração com a API do Groq.
O Groq oferece inferência ultrarrápida para modelos open-source.
"""
from fastapi import APIRouter, HTTPException, Depends
from groq import Groq
import logging

from app.config import get_settings, Settings
from app.models.schemas import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/groq", tags=["Groq"])


def get_groq_client(settings: Settings = Depends(get_settings)) -> Groq:
    """Dependency injection para cliente Groq"""
    return Groq(api_key=settings.groq_api_key)


@router.post("/chat", response_model=ChatResponse)
async def groq_chat(
    request: ChatRequest,
    client: Groq = Depends(get_groq_client)
):
    """
    Endpoint para chat completion usando modelos do Groq.
    
    O Groq oferece inferência ultrarrápida com modelos como:
    - Llama 3.1 (70B e 8B)
    - Mixtral 8x7B
    - Gemma 2
    
    Vantagens do Groq:
    - Latência extremamente baixa (tokens/segundo muito alto)
    - Modelos open-source de alta qualidade
    - Custo competitivo
    """
    try:
        # Modelos disponíveis no Groq
        model = request.model or "llama-3.1-70b-versatile"
        
        logger.info(f"Groq chat request - model: {model}")
        
        response = client.chat.completions.create(
            model=model,
            messages=[msg.model_dump() for msg in request.messages],
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            model=response.model,
            provider="groq",
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        )
    except Exception as e:
        logger.error(f"Groq chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/models")
async def list_groq_models():
    """
    Lista os modelos mais populares disponíveis no Groq.
    
    Esta lista não é exaustiva, mas inclui os modelos mais utilizados.
    Consulte a documentação do Groq para a lista completa atualizada.
    """
    return {
        "models": [
            {
                "id": "llama-3.1-70b-versatile",
                "description": "Llama 3.1 70B - Melhor equilíbrio entre qualidade e velocidade",
                "context_window": "128k tokens"
            },
            {
                "id": "llama-3.1-8b-instant",
                "description": "Llama 3.1 8B - Extremamente rápido, ótimo para tarefas simples",
                "context_window": "128k tokens"
            },
            {
                "id": "mixtral-8x7b-32768",
                "description": "Mixtral 8x7B - Ótimo para contextos longos e raciocínio",
                "context_window": "32k tokens"
            },
            {
                "id": "gemma2-9b-it",
                "description": "Gemma 2 9B - Modelo do Google, equilibrado",
                "context_window": "8k tokens"
            }
        ]
    }
