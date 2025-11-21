"""
Schemas Pydantic para validação de requisições e respostas.
Define os modelos de dados utilizados pela API.
"""
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class ModelProvider(str, Enum):
    """Enum para os provedores de modelos suportados"""
    OPENAI = "openai"
    GROQ = "groq"


class ChatMessage(BaseModel):
    """Modelo para uma mensagem no chat"""
    role: str = Field("user", description="Papel da mensagem: system, user ou assistant")
    content: str = Field("Me diga em poucas palavras o que seria inteligência artificial", description="Conteúdo da mensagem")


class ChatRequest(BaseModel):
    """Modelo para requisição de chat completion"""
    messages: list[ChatMessage] = Field(..., description="Lista de mensagens do chat")
    model: Optional[str] = Field("gpt-4o-mini", description="Modelo específico a ser usado")
    temperature: float = Field(0.7, ge=0, le=2, description="Criatividade das respostas")
    max_tokens: int = Field(1000, ge=1, le=4000, description="Máximo de tokens na resposta")


class ChatResponse(BaseModel):
    """Modelo para resposta de chat completion"""
    content: str = Field(..., description="Resposta gerada pelo modelo")
    model: str = Field(..., description="Modelo utilizado")
    provider: str = Field(..., description="Provedor do modelo")
    usage: dict = Field(..., description="Informações de uso de tokens")


class EmbeddingRequest(BaseModel):
    """Modelo para requisição de embedding"""
    text: str = Field(..., description="Texto para gerar embedding")
    

class EmbeddingResponse(BaseModel):
    """Modelo para resposta de embedding"""
    embedding: list[float] = Field(..., description="Vetor de embedding")
    dimensions: int = Field(..., description="Dimensões do vetor")
