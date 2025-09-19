from pydantic import BaseModel, EmailStr
from typing import Optional

class TextRequest(BaseModel):
    text: str

class QueryRequest(BaseModel):
    latex: str
    query: str

class UserRegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLoginRequest(BaseModel):
    username: str
    password: str

class UpdateUserRequest(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None

class ExportRequest(BaseModel):
    latex: str
    format: str  # "excel", "markdown", "html"
