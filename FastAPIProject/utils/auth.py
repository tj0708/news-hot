from fastapi import HTTPException, Header, Depends,status
from sqlalchemy.ext.asyncio import AsyncSession
from crud.user import get_user_by_token
from config.db_config import get_db


# 整合 根据Token查询用户返回用户
async def get_current_user(
        authorization:str=Header(...,alias="Authorization"),
        db:AsyncSession=Depends(get_db)
):
    #Bearer xx
    #token=authorization.replace("Bearer ","")
    token=authorization
    user=await get_user_by_token(db,token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="令牌无效或令牌已过期")
    return user
