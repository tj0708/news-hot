from fastapi import APIRouter, Depends, HTTPException
from fastapi.params import Query
from sqlalchemy.ext.asyncio import AsyncSession

from config import db_config
from config.db_config import get_db
from crud import news
from crud.news import get_news_list, get_news_count, get_news, update_news_views,related_news

news_router = APIRouter(prefix="/api/news",tags=["news"])

# 获取新闻分类
@news_router.get("/categories")
async def get_categories(skip:int=0,limit:int=100,db:AsyncSession=Depends(get_db)):
    #要获取新闻信息->先定义模型类->封装方法
    categories=await news.get_category(db,skip,limit)
    return {
        "code":200,
        "msg":"success",
        "data":categories
    }


#获取新闻列表
@news_router.get("/list")
async def get_news_lists(
        category_id:int=Query(...,alias="categoryId"),
        db:AsyncSession=Depends(get_db),
        page:int=1,
        pagesize:int=Query(default=10,le=100,alias="pageSize")
      ):
    offset = (page-1)*pagesize
    news_list=await get_news_list(db,category_id,offset,pagesize)
    total_count=await get_news_count(db,category_id)
    #是否还有更多
    #跳过的数量+现在的数量<所有数量
    has_more=offset+pagesize<total_count
    return {
        "code":200,
        "message":"success",
        "data":{
            "list":news_list,
            "total":total_count,
            "hasMore":has_more
        }
    }

#获取新闻详情
@news_router.get("/detail")
async def get_news_detail(news_id:int=Query(...,alias="id"),db:AsyncSession=Depends(get_db)):
    #获取新闻详情->浏览量+1->相关新闻
    news_details=await get_news(db,news_id)
    if not news_details:
        raise HTTPException(status_code=404,detail="新闻不存在")
    views_res=await update_news_views(db, news_id)

    if not views_res:
        raise HTTPException(
            status_code=404,
            detail="更新浏览量失败"
        )
    relatednews=await related_news(db,news_details.category_id,news_details.id)
    return {
        "code":200,
        "message":"success",
        "data": {
            "id":news_id,
            "title":news_details.title,
            "content":news_details.content,
            "image":news_details.image,
            "author":news_details.author,
            "publishTime":news_details.publish_time,
            "categoryId":news_details.category_id,
            "views":news_details.views,
            "relatedNews":relatednews
        }
    }