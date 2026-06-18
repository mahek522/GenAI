from pydantic import BaseModel, Field
from typing import List


class ReviewSchema(BaseModel):
    review_id: int
    review_text: str
    rating: float


class ReviewEmbeddingSchema(BaseModel):
    review_id: int
    review_text: str
    embedding: List[float]


class QuerySchema(BaseModel):
    query: str = Field(
        min_length=2,
        description="User search query"
    )


class SearchResultSchema(BaseModel):
    review_id: int
    review_text: str
    similarity_score: float