from fastapi import APIRouter, status
from app.schemas.agent_schemas import ChatResponse, chatRequest
from app.services.agent_service import chat, get_context_tool

router = APIRouter()


@router.get("/health", status_code=status.HTTP_200_OK, response_model=dict)
def check_healh():
    return {"success": True}


@router.post("/messages", status_code=status.HTTP_200_OK, response_model=ChatResponse)
def get_agent_response(*, data_in: chatRequest):
    query_and_context = get_context_tool(query=data_in.message)
    answer = chat(message_with_context=query_and_context)
    return answer
