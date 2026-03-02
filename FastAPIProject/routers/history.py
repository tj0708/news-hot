from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud.history import addHistory, getHistory, getHistoryCount
from models.user import User
from schemas.history import HistoryAdd, HistoryList, HistoryData
from utils.auth import get_current_user
from utils.responses import success_response

history_router = APIRouter(
    prefix="/api/history",
    tags=["history"],
)

#添加浏览记录
@history_router.post("/add")
async def add_history(
        data: HistoryAdd,
        user:User=Depends(get_current_user),
        db:AsyncSession=Depends(get_db),
):
    history=await addHistory(db, user.id, data.news_id)
    return success_response(message="添加成功",data=history)


#获取浏览历史列表
@history_router.get("/list")
async def list_history(
        page:int=1,
        pagesize:int=Query(default=10,le=100),
        user: User = Depends(get_current_user),
        db:AsyncSession=Depends(get_db),
):
    offset=(page-1)*pagesize
    results=await getHistory(db, user.id, offset,pagesize)
    # 总数
    count = await getHistoryCount(db, user.id)
    # has_more
    has_more = len(results) + offset < count
    items = [
        HistoryList(
            id=news.id,
            title=news.title,
            description=news.description or "",
            image=news.image or "",
            publishTime=news.publish_time,
            categoryId=news.category_id,
            views=news.views,
            viewTime=view_time
        )
        for news, view_time in results
    ]
    res = HistoryData(hasMore=has_more, total=count, list=items)
    return success_response(message="获取浏览历史列表成功",data=res)