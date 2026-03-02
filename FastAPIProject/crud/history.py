from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.history import History
from models.news import News


#添加浏览记录
async def addHistory(db:AsyncSession,user_id:int,news_id:int):
    history=History(user_id=user_id,news_id=news_id)
    db.add(history)
    await db.commit()
    await db.refresh(history)
    return history

#获取浏览历史列表
async def getHistory(db:AsyncSession,user_id:int,skip:int=0,limit:int=10):
    stmt=(select(News,History.view_time)
          .join(History,History.news_id==News.id)
          .where(History.user_id==user_id)
          .offset(skip).limit(limit))
    result=await db.execute(stmt)
    return result.all()

#获取浏览历史总数
async def getHistoryCount(db:AsyncSession,user_id:int):
    stmt=select(func.count(History.id)).where(History.user_id == user_id)
    result=await db.execute(stmt)
    return result.scalar_one_or_none()