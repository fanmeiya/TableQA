from pydantic import BaseModel
from typing import Optional

class LatexResponse(BaseModel):
    text: str
    image: str
    # markdown: str

class AnswerResponse(BaseModel):
    think: str
    answer: str

class UserInfo(BaseModel):
    id: int
    username: str
    email: str

class AuthResponse(BaseModel):
    access_token: str
    token_type: str
    user_info: UserInfo

class ProfileResponse(BaseModel):
    user_info: UserInfo

class ProfileUpdateResponse(BaseModel):
    success: bool
    message: str
    user_info: UserInfo

class ExportResponse(BaseModel):
    format: str
    content: str
    filename: str
    content_type: str
