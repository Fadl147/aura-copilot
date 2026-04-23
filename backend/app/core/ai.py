from openai import AsyncOpenAI
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db.models import CustomerReview
from app.core.config import settings

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

async def generate_embedding(text: str) -> list[float]:
    """Generates a 1536-dimensional vector using OpenAI's small model."""
    response = await client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

async def query_reviews_rag(db: Session, org_id: int, user_query: str) -> str:
    """
    1. Embeds the user query.
    2. Performs a similarity search in PGVector restricted by org_id (RLS).
    3. Feeds results to GPT-4 to synthesize an answer.
    """
    # 1. Get embedding for the question
    query_vector = await generate_embedding(user_query)

    # 2. Vector Search (L2 distance)
    # Using SQLAlchemy 2.0 style syntax
    stmt = (
        select(CustomerReview)
        .where(CustomerReview.org_id == org_id)
        .order_by(CustomerReview.vector_embedding.l2_distance(query_vector))
        .limit(5)
    )
    relevant_reviews = db.scalars(stmt).all()

    if not relevant_reviews:
        return "I couldn't find any relevant customer reviews for this inquiry."

    # 3. Construct the prompt
    context = "\n---\n".join([
        f"Source: {r.source} | Sentiment: {r.sentiment_score}\nReview: {r.content}" 
        for r in relevant_reviews
    ])
    
    system_prompt = (
        "You are 'Aura', a helpful BI assistant for local retailers. "
        "Answer the user's question using ONLY the provided customer review context. "
        "Be concise, highlight specific pain points or praises, and format nicely."
    )

    # 4. Generate AI synthesis
    completion = await client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {user_query}"}
        ],
        temperature=0.3 # Keep it analytical, not overly creative
    )

    return completion.choices[0].message.content