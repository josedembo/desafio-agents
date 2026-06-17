from app.services.helpers import (
    LocalStorageVectorDatabse,
    get_data,
    generate_nodes,
    augmant_metadata,
)
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.core import Document
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.core.schema import NodeWithScore
import json
from typing import Optional, List
from app.core.config import settings
from app.services.llm import get_llm_with_provider
from llama_index.core.llms import ChatMessage, MessageRole
from app.schemas.agent_schemas import ChatResponse
from app.prompts.llm_prompts import SYSTEM_PROMPT


def genearte_index():
    # Base do conhecimento
    KB_URL = settings.KB_URL
    documents = get_data([KB_URL])
    nodes = generate_nodes(documents, chunk_size=350, chunck_overlap=30)
    for node in nodes:
        augmant_metadata(node)
    lcoal_storade_db = LocalStorageVectorDatabse("./tmp/storage")

    embed = GoogleGenAIEmbedding(model_name="gemini-embedding-2")
    index = lcoal_storade_db.create_index(embed_model=embed, nodes=nodes)
    return index


def get_context(
    query: Optional[str] = None,
    index_retriver=None,
    top_k: int = 3,
    nodes: Optional[List[Document]] = None,
) -> tuple[str, list[dict]]:
    """Retorna o contexto formatado e os metadados dos chunks."""
    nodes_to_use: List[Document] = None
    if nodes:
        nodes_to_use = nodes
        contexto = "\n\n---\n\n".join(
            f"[Fonte {i+1}]\n{node.get_content()}"
            for i, node in enumerate(nodes_to_use)
        )
    else:
        nodes: list[NodeWithScore] = index_retriver.retrieve(query)
        nodes_to_use = nodes

        contexto = "\n\n---\n\n".join(
            f"[Fonte {i+1}]\n{node.get_content()}"
            for i, node in enumerate(nodes_to_use)
        )

    # Metadados de cada chunk para passar ao prompt
    sources_info = [
        {
            "indice": i + 1,
            "url": node.metadata.get("url", "desconhecido"),
            "sections": node.metadata.get("sections", []),
        }
        for i, node in enumerate(nodes_to_use)
    ]

    return contexto, sources_info


def get_context_tool(query: str) -> str:
    """Retorna o contexto da Mensagem para a LLM"""
    context: str = None
    sources_info: list[dict] = None

    if settings.USE_ENBEDDINGS:
        index_as_retriver = genearte_index()
        context, sources_info = get_context(query, index_retriver=index_as_retriver)
    else:
        documets = get_data([settings.KB_URL])
        nodes = generate_nodes(documents=documets)
        context, sources_info = get_context(nodes=nodes)

    message_with_context = f"""
        CONTEXTO PARA A RESPOSTA:
        {context}

        FONTES UTLIZADAS PARA O CONTEXTO:
        {json.dumps(sources_info, ensure_ascii=False, indent=2)}

        PERGUNTA:
        {query}
        """
    return message_with_context


def chat(message_with_context: str) -> ChatResponse:
    llm = get_llm_with_provider(provider="groq")

    messages: list[ChatMessage] = [
        ChatMessage(role=MessageRole.SYSTEM, content=SYSTEM_PROMPT),
    ]
    messages.append(ChatMessage(role=MessageRole.USER, content=message_with_context))

    response = llm.chat(
        messages,
        response_format={"type": "json_object"},  # suportado no Groq, OpenAI, Gemini
    )

    raw = response.message.content
    return ChatResponse.model_validate_json(raw)
