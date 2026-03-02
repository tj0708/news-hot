from fastapi import APIRouter, Body, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud.favorite import isfavorite, addFavorite, removeFavorite, getFavorite, getFavoriteCount, clearFavorite
from models.user import User
from schemas.favorite import FavoriteCheckResponse, FavoriteAdd, FavoriteData, FavoriteList
from utils.auth import get_current_user
from utils.responses import success_response

favorite_router = APIRouter(prefix="/api/favorite", tags=["favorite"])

#检查是否收藏
@favorite_router.get("/check")
async def check(
    user: User = Depends(get_current_user),
    news_id: int = Query(..., alias="newsId"),
    db: AsyncSession = Depends(get_db),
):
    res = await isfavorite(db, user.id, news_id)
    return success_response(message="success", data=FavoriteCheckResponse(isFavorite=res))

#添加收藏
@favorite_router.post("/add")
async def add_favorite(
    data: FavoriteAdd,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    res = await addFavorite(db, data.news_id, user.id)
    return success_response(message="favorite added", data=res)

#删除收藏
@favorite_router.delete("/remove")
async def remove_favorite(
        news_id: int = Query(..., alias="newsId"),
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db),
):
    res = await isfavorite(db, user.id, news_id)
    if not res:
        raise HTTPException(status_code=404, detail="favorite not found")
    await removeFavorite(db, user.id, news_id)
    return success_response(message="取消收藏成功")

#获取新闻列表
@favorite_router.get("/list")
async def favorite_list(
        user: User = Depends(get_current_user),
        page: int = Query(1),
        page_size: int = Query(10,le=100,alias="pageSize"),
        db: AsyncSession = Depends(get_db),
):
    offset=(page-1)*page_size
    results=await getFavorite(db, user.id, offset, page_size)
    #总数
    count=await getFavoriteCount(db, user.id)
    #has_more
    has_more=len(results)+offset<count
    items = [
        FavoriteList(
            id=news.id,
            title=news.title,
            description=news.description or "",
            image=news.image or "",
            publishTime=news.publish_time,
            categoryId=news.category_id,
            views=news.views,
            favoriteTime=favorite_time,
        )
        for news, favorite_time in results
    ]
    res=FavoriteData(hasMore=has_more,total=count,list=items)
    return success_response(message="获取收藏新闻列表成功",data=res)

#清空所有收藏
@favorite_router.delete("/clear")
async def clear_favorite(
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db),
):
    count=await clearFavorite(db, user.id)
    return success_response(message=f"成功删除{count}条记录")
