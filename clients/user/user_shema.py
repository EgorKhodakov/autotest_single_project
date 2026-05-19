from pydantic import BaseModel, Field, EmailStr, ConfigDict


class UserSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    """
    Базовая модель пользователя
    """
    id : int | None
    username : str
    first_name : str | None = Field(alias="firstName")
    last_name : str | None = Field(alias="lastName")
    email : EmailStr
    password : str
    phone : str | None
    user_status : int = Field(alias="userStatus")

class UpdateUserRequestSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    """
    Модель для запроса на обновление пользователя
    """
    id: int | None
    username: str | None
    first_name: str | None = Field(alias="firstName")
    last_name: str | None = Field(alias="lastName")
    email: EmailStr | None
    password: str | None
    phone: str | None
    user_status: int | None = Field(alias="userStatus")


class LoginUserRequestSchema(BaseModel):
    """
    Модель для авторизации пользователя
    """
    username: str
    password: str


class CreateUserRequestSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    """
    Модель для запроса на создание пользователя
    """
    id: int | None
    username: str
    first_name: str | None = Field(alias="firstName")
    last_name: str | None = Field(alias="lastName")
    email: EmailStr
    password: str
    phone: str | None
    user_status: int = Field(alias="userStatus")


class CreateUserResponseSchema(BaseModel):
    """
    Модель ответа на создание пользователя
    """
    code: int
    type: str
    message: str

class LoginResponseSchema(BaseModel):
    """
    модель ответа получаемого при авторизации пользователя
    """
    code: int
    type: str
    message: str

