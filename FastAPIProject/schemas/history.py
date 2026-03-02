from datetime import datetime
from typing import List

from pydantic import BaseModel, Field, ConfigDict


class HistoryAdd(BaseModel):
    news_id: int=Field(...,alias="newsId")

class HistoryList(BaseModel):
    id: int=Field(...,alias="id")
    title: str=Field(...,description="新闻标题")
    description: str=Field(...,alias="description")
    image: str=Field(...,alias="image")
    publish_time: datetime=Field(...,alias="publishTime")
    category_id: int=Field(...,alias="categoryId")
    views: int=Field(...,alias="views")
    view_time: datetime=Field(...,alias="viewTime")
    model_config = ConfigDict(populate_by_name=True)

class HistoryData(BaseModel):
    list: List[HistoryList]
    total: int=Field(...,alias="total")
    has_more: bool=Field(...,alias="hasMore")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )
