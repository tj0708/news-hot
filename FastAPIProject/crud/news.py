from sqlalchemy import select, func, update

from models.news import Category, News
from sqlalchemy.ext.asyncio import AsyncSession
from models.news import Category
async def get_category(db:AsyncSession,skip:int=0,limit:int=100):
    stmt=select(Category).offset(skip).limit(limit)
    results = await db.execute(stmt)
    return results.scalars().all()
async def get_news_list(db:AsyncSession,category_id:int,skip:int=0,limit:int=10):
    #先筛选出具体分类，再做分页
    stmt=select(News).where(News.category_id==category_id).offset(skip).limit(limit)
    results = await db.execute(stmt)
    return results.scalars().all()
async def get_news_count(db:AsyncSession,category_id:int):
    stmt=select(func.count(News.id)).where(News.category_id==category_id)  #注意News要加id
    results = await db.execute(stmt)
    return results.scalar_one()
async def get_news(db:AsyncSession,news_id:int):
    stmt=select(News).where(News.id==news_id)
    results = await db.execute(stmt)
    return results.scalar_one_or_none()
async def update_news_views(db:AsyncSession,news_id:int):
    stmt=update(News).where(News.id==news_id).values(views=News.views+1)
    result=await db.execute(stmt)
    await db.commit()
    #检查是否命中
    return result.rowcount>0
async def related_news(db:AsyncSession,category_id:int,news_id:int,limit:int=5):
    stmt=(select(News).where(News.category_id==category_id).where(News.id!=news_id)
     .order_by(News.views.desc(),News.publish_time.desc()).limit(limit))
    results = await db.execute(stmt)
    return [{
        "id": news_id,
        "title": news_details.title,
        "content": news_details.content,
        "publishTime": news_details.publish_time,
        "views": news_details.views
    } for news_details in results.scalars().all()]