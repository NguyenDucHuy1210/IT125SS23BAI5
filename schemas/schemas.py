from pydantic import BaseModel, HttpUrl


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class ResourceCreate(BaseModel):
    title: str
    description: str
    url: HttpUrl


class ResourceUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    url: HttpUrl | None = None


class ResourceResponse(BaseModel):
    id: int
    title: str
    description: str
    url: str
    owner: str
    is_published: bool