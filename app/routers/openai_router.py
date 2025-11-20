"""
Router para integração com a API da OpenAI.
Inclui endpoints para chat completion e geração de embeddings.
"""
from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.responses import StreamingResponse
from openai import OpenAI
import json
import logging

from app.config import get_settings, Settings
from app.models.schemas import (
    ChatRequest, 
    ChatResponse, 
    EmbeddingRequest, 
    EmbeddingResponse
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/openai", tags=["OpenAI"])


def get_openai_client(settings: Settings = Depends(get_settings)) -> OpenAI:
    """Dependency injection para cliente OpenAI"""
    return OpenAI(api_key=settings.openai_api_key)


@router.post("/chat", response_model=ChatResponse)
async def openai_chat(
    request: ChatRequest,
    client: OpenAI = Depends(get_openai_client)
):
    """
    Endpoint para chat completion usando modelos da OpenAI.
    
    Modelos recomendados:
    - gpt-4o-mini: Rápido e econômico
    - gpt-4o: Mais capaz
    - gpt-4-turbo: Ótimo custo-benefício
    """
    try:
        model = request.model or "gpt-4o-mini"
        
        logger.info(f"OpenAI chat request - model: {model}")
        
        response = client.chat.completions.create(
            model=model,
            messages=[msg.model_dump() for msg in request.messages],
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            model=response.model,
            provider="openai",
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        )
    except Exception as e:
        logger.error(f"OpenAI chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat/stream")
async def openai_chat_stream(
    request: ChatRequest,
    client: OpenAI = Depends(get_openai_client)
):
    """
    Endpoint com streaming para respostas em tempo real.
    Ideal para interfaces de chat onde o usuário quer ver a resposta
    sendo gerada em tempo real.
    """
    async def generate():
        try:
            model = request.model or "gpt-4o-mini"
            
            logger.info(f"OpenAI stream request - model: {model}")
            
            stream = client.chat.completions.create(
                model=model,
                messages=[msg.model_dump() for msg in request.messages],
                temperature=request.temperature,
                max_tokens=request.max_tokens,
                stream=True
            )
            
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    yield f"data: {json.dumps({'content': content})}\n\n"
            
            yield "data: [DONE]\n\n"
            
        except Exception as e:
            logger.error(f"OpenAI stream error: {str(e)}")
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )


@router.post("/embeddings", response_model=EmbeddingResponse)
async def openai_embeddings(
    request: EmbeddingRequest,
    client: OpenAI = Depends(get_openai_client)
):
    """
    Gera embeddings de texto usando text-embedding-3-small da OpenAI.
    
    Embeddings são vetores numéricos que representam o significado semântico
    do texto. São úteis para:
    - Busca semântica
    - Sistemas RAG (Retrieval-Augmented Generation)
    - Clustering de documentos
    - Recomendações baseadas em similaridade
    """
    try:
        logger.info("OpenAI embeddings request")
        
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=request.text
        )
        
        embedding = response.data[0].embedding
        
        return EmbeddingResponse(
            embedding=embedding,
            dimensions=len(embedding)
        )
    except Exception as e:
        logger.error(f"OpenAI embeddings error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
