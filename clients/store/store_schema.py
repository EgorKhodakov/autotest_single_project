from pydantic import BaseModel, Field, ConfigDict


class OrderSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    """
    Модель создания заказа
    """
    id: int | None = None
    pet_id: int  = Field(alias="petId")
    quantity: int | None = None
    ship_date: str | None = Field(alias="shipDate", default=None)
    status: str | None = None
    complete: bool | None = None

class OrderResponseSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    """
    Модель ответа запроса заказа
    """
    id: int
    pet_id: int  = Field(alias="petId")
    quantity: int | None = None
    ship_date: str | None = Field(alias="shipDate")
    status: str | None = None
    complete: bool | None = None
