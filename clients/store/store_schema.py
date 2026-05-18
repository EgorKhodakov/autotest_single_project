from pydantic import BaseModel, Field


class OrderSchema(BaseModel):
    """
    Модель создания заказа
    """
    id: int | None
    petId: int
    quantity: int | None
    shipDate: str | None
    status: str | None
    complete: bool | None

class OrderResponseSchema(BaseModel):
    """
    Модель ответа запроса заказа
    """
    id: int
    petId: int
    quantity: int | None
    shipDate: str | None
    status: str | None
    complete: bool | None
