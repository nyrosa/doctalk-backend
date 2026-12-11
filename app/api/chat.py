
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.retrieval_service import retrieval_service
from app.services.llm_service import llm_service
from app.services.context_builder import build_context

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)



@router.post("/ask")
def ask_question(request: ChatRequest):
    try:
        print("STEP 1: Starting retrieval...")

        results = retrieval_service.retrieve(
            question=request.question,
            top_k=request.top_k
        )

        print(f"STEP 1 SUCCESS: Retrieved {len(results)} chunks")

        if not results:
            raise HTTPException(
                status_code=404,
                detail="No relevant documents found."
            )

        print("STEP 2: Building context...")

        context = build_context(results)

        print("STEP 2 SUCCESS: Context built")

        print("STEP 3: Connecting to Ollama...")

        answer = llm_service.generate_answer(
            question=request.question,
            context=context
        )

        print("STEP 3 SUCCESS: Answer generated")

        return {
            "question": request.question,
            "answer": answer,
            "total_sources": len(results),
            "sources": [
                {
                    "filename": chunk["metadata"].get("filename"),
                    "chunk_index": chunk["metadata"].get("chunk_index"),
                    "text": chunk["text"],
                    "distance": chunk["distance"]
                }
                for chunk in results
            ]
        }

    except HTTPException:
        raise

    except Exception as e:
        import traceback

        print("ERROR TYPE:", type(e).__name__)
        print("ERROR MESSAGE:", repr(e))
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"{type(e).__name__}: {repr(e)}"
        )

@router.post("/retrieve")
def retrieve_documents(request: ChatRequest):

    try:
        results = retrieval_service.retrieve(
            question=request.question,
            top_k=request.top_k
        )

        if not results:
            raise HTTPException(
                status_code=404,
                detail="No relevant documents found."
            )

        return {
            "question": request.question,
            "total_results": len(results),
            "retrieved_chunks": results
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Retrieval failed."
        )
