from fastapi import APIRouter, HTTPException, status
from psycopg2.errors import ForeignKeyViolation

from database import get_connection
from schemas import Service, ServiceCreate, ServiceUpdate


router = APIRouter(prefix="/services", tags=["services"])


@router.get("/", response_model=list[Service])
def get_services():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, name, category_id, photo, price, description
                FROM services
                ORDER BY id
                """
            )
            return cur.fetchall()


@router.get("/{service_id}", response_model=Service)
def get_service(service_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, name, category_id, photo, price, description
                FROM services
                WHERE id = %s
                """,
                (service_id,),
            )
            service = cur.fetchone()

    if service is None:
        raise HTTPException(status_code=404, detail="Service not found")
    return service


@router.post("/", response_model=Service, status_code=status.HTTP_201_CREATED)
def create_service(service: ServiceCreate):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO services (name, category_id, photo, price, description)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING id, name, category_id, photo, price, description
                    """,
                    (
                        service.name,
                        service.category_id,
                        service.photo,
                        service.price,
                        service.description,
                    ),
                )
                return cur.fetchone()
    except ForeignKeyViolation as exc:
        raise HTTPException(status_code=400, detail="Category does not exist") from exc


@router.put("/{service_id}", response_model=Service)
def update_service(service_id: int, service: ServiceUpdate):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    UPDATE services
                    SET name = %s,
                        category_id = %s,
                        photo = %s,
                        price = %s,
                        description = %s
                    WHERE id = %s
                    RETURNING id, name, category_id, photo, price, description
                    """,
                    (
                        service.name,
                        service.category_id,
                        service.photo,
                        service.price,
                        service.description,
                        service_id,
                    ),
                )
                updated = cur.fetchone()
    except ForeignKeyViolation as exc:
        raise HTTPException(status_code=400, detail="Category does not exist") from exc

    if updated is None:
        raise HTTPException(status_code=404, detail="Service not found")
    return updated


@router.delete("/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_service(service_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM services WHERE id = %s RETURNING id",
                (service_id,),
            )
            deleted = cur.fetchone()

    if deleted is None:
        raise HTTPException(status_code=404, detail="Service not found")
    return None
