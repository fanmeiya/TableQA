from fastapi import APIRouter, UploadFile, File, HTTPException, Header
from fastapi.responses import StreamingResponse, HTMLResponse, RedirectResponse
import os
from datetime import timedelta, datetime
from schemas.request_schemas import *
from schemas.response_schemas import *
from services import image_to_text, query_answer
from utils.auth import create_user, authenticate_user, create_access_token,get_current_user_id, get_user_by_id, update_user_profile, ACCESS_TOKEN_EXPIRE_MINUTES
from utils.latex_converters import latex_to_excel, latex_to_markdown, latex_to_html
import json
router = APIRouter()

@router.post("/image2latex", response_model=LatexResponse)
async def upload_image(file: UploadFile = File(...)):
    text, image = await image_to_text.run_model(file)
    return LatexResponse(text=text, image=image)

@router.post("/query", response_model=AnswerResponse)
def query(req: QueryRequest):
    think,answer = query_answer.answer(req.latex, req.query)
    return AnswerResponse(answer=answer,think=think)

@router.post("/query-stream", response_model=AnswerResponse)
def query_stream(req: QueryRequest):
    try:
        # 创建一个函数来转换生成器输出为SSE格式

            
        # 获取生成器对象
        stream_generator = query_answer.answer(req.latex, req.query, stream=True)
        
        # 创建并返回流式响应
        return StreamingResponse(
            content=stream_generator,
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"  # 禁用Nginx代理缓冲
            }
        )
    except Exception as e:
        # 处理初始化阶段的错误
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/register", response_model=AuthResponse)
def register(req: UserRegisterRequest):
    """用户注册"""
    # 创建用户
    user_info = create_user(req.username, req.email, req.password)
    if not user_info:
        raise HTTPException(status_code=400, detail="Username or email already exists")
    
    # 生成访问令牌
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"user_id": user_info["id"], "username": user_info["username"]},
        expires_delta=access_token_expires
    )
    
    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        user_info=UserInfo(
            id=user_info["id"],
            username=user_info["username"],
            email=user_info["email"]
        )
    )

@router.post("/login", response_model=AuthResponse)
def login(req: UserLoginRequest):
    """用户登录"""
    user_info = authenticate_user(req.username, req.password)
    if not user_info:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    # 生成访问令牌
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"user_id": user_info["id"], "username": user_info["username"]},
        expires_delta=access_token_expires
    )
    
    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        user_info=UserInfo(
            id=user_info["id"],
            username=user_info["username"],
            email=user_info["email"]
        )
    )

@router.post("/export", response_model=ExportResponse)
def export_table(req: ExportRequest):
    """导出LaTeX表格为指定格式"""
    if req.format not in ["excel", "markdown", "html"]:
        raise HTTPException(status_code=400, detail="Unsupported format. Use 'excel', 'markdown', or 'html'")
    
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if req.format == "excel":
            content = latex_to_excel(req.latex)
            filename = f"table_{timestamp}.xlsx"
            content_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        elif req.format == "markdown":
            content = latex_to_markdown(req.latex)
            filename = f"table_{timestamp}.md"
            content_type = "text/markdown"
        elif req.format == "html":
            content = latex_to_html(req.latex)
            filename = f"table_{timestamp}.html"
            content_type = "text/html"
        
        return ExportResponse(
            format=req.format,
            content=content,
            filename=filename,
            content_type=content_type
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {str(e)}")

@router.get("/profile", response_model=ProfileResponse)
def get_user_profile(authorization: str = Header(..., alias="Authorization")):
    """获取用户个人信息。"""
    try:
        user_id = get_current_user_id(authorization)
        user_info = get_user_by_id(user_id)
        
        if not user_info:
            raise HTTPException(status_code=404, detail="User not found")
        
        return ProfileResponse(user_info=user_info)
    
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get profile: {str(e)}")

@router.put("/profile", response_model=ProfileUpdateResponse)
def update_user_profile_endpoint(
    req: UpdateUserRequest,
    authorization: str = Header(..., alias="Authorization")
):
    """更新用户个人信息。"""
    try:
        user_id = get_current_user_id(authorization)
        
        # Update profile
        success = update_user_profile(user_id, req.email, req.password)
        if not success:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get updated user info
        updated_user = get_user_by_id(user_id)
        
        return ProfileUpdateResponse(
            success=True,
            message="Profile updated successfully",
            user_info=updated_user
        )
    
    except ValueError as e:
        if "Email already in use" in str(e):
            raise HTTPException(status_code=400, detail=str(e))
        raise HTTPException(status_code=401, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update profile: {str(e)}")
