from datetime import datetime
from typing import List

from pydantic import BaseModel, ConfigDict, Field


class FavoriteCheckResponse(BaseModel):
    is_favorite: bool=Field(...,alias="isFavorite")

class FavoriteAdd(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    news_id: int=Field(...,alias="newsId")

class FavoriteList(BaseModel):
    id: int=Field(...,alias="id")
    title: str=Field(...,description="新闻标题")
    description: str=Field(...,alias="description")
    image: str=Field(...,alias="image")
    publish_time: datetime=Field(...,alias="publishTime")
    category_id: int=Field(...,alias="categoryId")
    views: int=Field(...,alias="views")
    favorite_time: datetime=Field(...,alias="favoriteTime")
    model_config = ConfigDict(populate_by_name=True)
class FavoriteData(BaseModel):
    list: List[FavoriteList]
    total: int=Field(...,alias="total")
    has_more: bool=Field(...,alias="hasMore")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )
