from fastapi import FastAPI
from routers import api
from fastapi.staticfiles import StaticFiles
import os
from contextlib import asynccontextmanager
from utils.qwen import load_model  # 导入模型加载函数
from utils.auth import init_test_user  # 导入测试用户初始化函数

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动事件
    print("Starting up application...")
    print("Loading Qwen-VL model to GPU...")
    
    # 预加载模型到 GPU
    try:
        model, processor = load_model()
        if model is not None and processor is not None:
            print("Model loaded successfully and cached in memory!")
        else:
            print("Failed to load model during startup")
    except Exception as e:
        print(f"Error loading model during startup: {e}")
    
    # 初始化测试用户
    init_test_user()
    
    yield  # 这里是应用运行的地方
    
    # 关闭事件
    print("Shutting down application...")
    from utils.qwen import clear_model_cache
    clear_model_cache()
    print("Model cache cleared")

# 关键：在创建 FastAPI 应用时传入 lifespan 参数
app = FastAPI(
    title="Table Recognition & QA",
    description="Image → Latex → Markdown + Image → QA",
    version="0.1.0",
    lifespan=lifespan  # 添加这行
)

app.include_router(api.router, prefix="/api")

# 设置静态文件目录
images_dir = os.path.join(os.path.dirname(__file__), "images")
os.makedirs(images_dir, exist_ok=True)
app.mount("/images", StaticFiles(directory=images_dir), name="images")