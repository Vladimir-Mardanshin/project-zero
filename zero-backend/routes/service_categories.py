from fastapi import APIRouter, HTTPException, status
from psycopg2.errors import ForeignKeyViolation

from database import get_connection
from schemas import ServiceCategory, ServiceCategoryCreate, ServiceCategoryUpdate


router = APIRouter(prefix="/service-categories", tags=["service_categories"])


@router.get("/", response_model=list[ServiceCategory])
def get_service_categories():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name FROM service_categories ORDER BY id")
            return cur.fetchall()


@router.get("/{category_id}", response_model=ServiceCategory)
def get_service_category(category_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, name FROM service_categories WHERE id = %s",
                (category_id,),
            )
            category = cur.fetchone()

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@router.post("/", response_model=ServiceCategory, status_code=status.HTTP_201_CREATED)
def create_service_category(category: ServiceCategoryCreate):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO service_categories (name)
                VALUES (%s)
                RETURNING id, name
                """,
                (category.name,),
            )
            return cur.fetchone()


@router.put("/{category_id}", response_model=ServiceCategory)
def update_service_category(category_id: int, category: ServiceCategoryUpdate):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE service_categories
                SET name = %s
                WHERE id = %s
                RETURNING id, name
                """,
                (category.name, category_id),
            )
            updated = cur.fetchone()

    if updated is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return updated


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_service_category(category_id: int):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM service_categories WHERE id = %s RETURNING id",
                    (category_id,),
                )
                deleted = cur.fetchone()
    except ForeignKeyViolation as exc:
        raise HTTPException(
            status_code=409,
            detail="Category is used by services",
        ) from exc

    if deleted is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return None
