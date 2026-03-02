from datetime import datetime

from sqlalchemy import Integer, ForeignKey, DateTime, func, Index
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase

from models.news import Base,News
from models.user import User
class HistoryBase(DeclarativeBase):
    pass
class History(HistoryBase):
    __tablename__="history"
    __table_args__ = (
        Index("fk_history_news_idx","news_id"),
        Index("fk_history_user_idx","user_id"),
        Index("idx_view_time","view_time")
    )
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="历史ID"
    )
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey(User.id), nullable=False, comment="用户ID"
    )
    news_id: Mapped[int] = mapped_column(
        Integer, ForeignKey(News.id), nullable=False, comment="新闻ID"
    )
    view_time: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), comment="浏览时间"
    )