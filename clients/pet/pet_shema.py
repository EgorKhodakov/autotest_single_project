from typing import List
from pydantic import BaseModel, Field, ConfigDict


class CategorySchema(BaseModel):
    """
    Описание модели Category
    """
    id: int | None
    name: str | None

class TagSchema(BaseModel):
    """
    Описание модели Tag
    """
    id : int | None
    name: str | None

class BasePetSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    """
    Базовая модель для работы с запросами по PET
    """
    category: CategorySchema  | None
    name: str
    photo_urls: List[str] = Field(alias="photoUrls")
    tags: List[TagSchema] | None
    status: str | None

class CreatePetSchema(BasePetSchema):
    """
    Модель создания питомца
    """
    pass

class UpdatePetSchema(BasePetSchema):
    """
    Модель для запроса на обновление питомца
    """
    id: int

class PetResponseSchema(BasePetSchema):
    """
    Модель для поиска питомца по ID
    """
    id: int

class UploadImageResponseSchema(BaseModel):
    """
    Описание модели UploadImage
    """
    code: int | None
    type: str | None
    message: str | None