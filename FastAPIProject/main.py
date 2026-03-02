from fastapi import FastAPI
from routers import news,user,favorite,history
from fastapi.middleware.cors import CORSMiddleware
from utils.exceptions_handlers import register_exception_handlers
app = FastAPI()
#注册全局异常处理
register_exception_handlers(app)
app.include_router(news.news_router)
app.include_router(user.user_router)
app.include_router(favorite.favorite_router)
app.include_router(history.history_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   #允许访问的源
    allow_credentials=True,
    allow_methods=["*"],   #允许访问的请求方法
    allow_headers=["*"],   #允许访问的请求头
)
@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

