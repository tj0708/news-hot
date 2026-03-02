from fastapi import HTTPException
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from models.favorite import Favorite
from models.news import News


#检查是否收藏
async def isfavorite(db:AsyncSession,user_id:int,news_id:int):
    stmt=select(Favorite).where((Favorite.news_id == news_id)&(Favorite.user_id == user_id))
    result=await db.execute(stmt)
    if result.scalar_one_or_none():
        return True
    else:
        return False

#添加用户收藏
async def addFavorite(db:AsyncSession,news_id:int,user_id:int):
    favor=Favorite(user_id=user_id,news_id=news_id)
    db.add(favor)
    await db.commit()
    await db.refresh(favor)
    return favor

#删除用户收藏
async def removeFavorite(db:AsyncSession,user_id:int,news_id:int):
    stmt=select(Favorite).where(
        (Favorite.news_id == news_id)&
        (Favorite.user_id == user_id)
    )
    result=await db.execute(stmt)
    favorite=result.scalar_one_or_none()
    if not favorite:
        raise HTTPException(status_code=404, detail="favorite not found")
    await db.delete(favorite)
    await db.commit()
    return

#删除所有收藏
async def clearFavorite(db:AsyncSession,user_id:int):
    stmt=select(Favorite.news_id).where(Favorite.user_id == user_id)
    result=await db.execute(stmt)
    news_ids=result.scalars().all()
    for news_id in news_ids:
        await removeFavorite(db,user_id,news_id)
    return len(news_ids)

#获取收藏列表
async def getFavorite(db:AsyncSession,user_id:int,skip:int=0,limit:int=10):
    stmt=(
        select(News, Favorite.created_at)
        .join(Favorite, Favorite.news_id == News.id)
        .where(Favorite.user_id == user_id)
        .offset(skip)
        .limit(limit)
    )
    result=await db.execute(stmt)
    return result.all()

#获取收藏新闻总数
async def getFavoriteCount(db:AsyncSession,user_id:int):
    stmt=select(func.count(Favorite.id)).where(Favorite.user_id == user_id)
    result=await db.execute(stmt)
    return result.scalar_one_or_none()
