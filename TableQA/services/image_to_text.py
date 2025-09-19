from fastapi import UploadFile
from utils.qwen import qwen_api
from utils.latex2img import latex_to_image
# from utils.latex2excel import latex_table_to_excel
import os
import uuid

# 修改为当前项目的 images 目录
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "images")

async def run_model(file: UploadFile) -> str:
    """
    接收图像文件, 调用本地模型, 返回LaTeX
    """
    # 确保目录存在
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    
    # 生成唯一文件名避免冲突
    file_extension = file.filename.split('.')[-1] if '.' in file.filename else 'png'
    unique_filename = f"{uuid.uuid4().hex}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    
    latex = qwen_api(file_path)
    
    img = latex_to_image(latex)

    # excel = latex_table_to_excel(latex)
    # excel = None
    return latex, img