from fastapi import APIRouter, HTTPException, status

from database import get_connection
from schemas import Review, ReviewCreate, ReviewUpdate


router = APIRouter(prefix="/reviews", tags=["reviews"])


@router.get("/", response_model=list[Review])
def get_reviews():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, full_name, text, rating
                FROM reviews
                ORDER BY id
                """
            )
            return cur.fetchall()


@router.get("/{review_id}", response_model=Review)
def get_review(review_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, full_name, text, rating
                FROM reviews
                WHERE id = %s
                """,
                (review_id,),
            )
            review = cur.fetchone()

    if review is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.post("/", response_model=Review, status_code=status.HTTP_201_CREATED)
def create_review(review: ReviewCreate):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO reviews (full_name, text, rating)
                VALUES (%s, %s, %s)
                RETURNING id, full_name, text, rating
                """,
                (review.full_name, review.text, review.rating),
            )
            return cur.fetchone()


@router.put("/{review_id}", response_model=Review)
def update_review(review_id: int, review: ReviewUpdate):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE reviews
                SET full_name = %s,
                    text = %s,
                    rating = %s
                WHERE id = %s
                RETURNING id, full_name, text, rating
                """,
                (review.full_name, review.text, review.rating, review_id),
            )
            updated = cur.fetchone()

    if updated is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated


@router.delete("/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_review(review_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM reviews WHERE id = %s RETURNING id",
                (review_id,),
            )
            deleted = cur.fetchone()

    if deleted is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return None
