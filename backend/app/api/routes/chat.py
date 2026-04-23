from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.dependencies import get_db, get_current_tenant
from app.schemas.core import RAGQuery, RAGResponse
from app.core.ai import query_reviews_rag

router = APIRouter()

@router.post("/chat", response_model=RAGResponse)
async def chat_with_reviews(
    query: RAGQuery,
    db: Session = Depends(get_db),
    org_id: int = Depends(get_current_tenant)
):
    try:
        # Calls the function we built in the previous step
        answer = await query_reviews_rag(db=db, org_id=org_id, user_query=query.question)
        return RAGResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Engine failure: {str(e)}")