import uuid
from datetime import datetime, timedelta
from fastapi import Header
from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession
from models.user import User, UserToken
from schemas.user import UserRequest, UserUpdateRequest
from utils import security
from utils.security import verify_password, get_password_hash


async def register_user_by_username(db:AsyncSession,username:str):
    stmt=select(User).where(User.username==username)
    result=await db.execute(stmt)
    return result.scalar_one_or_none()
async def create_user(db:AsyncSession,user_data:UserRequest):#先加密再添加
    encrypted_password=security.get_password_hash(user_data.password)
    user=User(
        username=user_data.username,
        password=encrypted_password,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
async def create_token(db:AsyncSession,user_id:int):
    #先生成token，检测是否已有token
    token=str(uuid.uuid4())
    stmt=select(UserToken).where(UserToken.user_id==user_id)
    result=await db.execute(stmt)
    user_token=result.scalar_one_or_none()
    if user_token:
        user_token.token = token
    else:
        user_token = UserToken(user_id=user_id, token=token)
    user_token.expires_at = datetime.now() + timedelta(days=7)
    db.add(user_token)
    await db.commit()
    await db.refresh(user_token)
    return token
async def login(db:AsyncSession,user_data:UserRequest):
    user=await register_user_by_username(db,user_data.username)
    if not user:
        """如果没有该账户"""
        return None
    password=user.password
    res=verify_password(user_data.password,password)
    if res:
        return user
    else:
        return None

async def get_user_by_token(db:AsyncSession,token:str):
    stmt=select(UserToken).where(UserToken.token==token)
    result=await db.execute(stmt)
    db_token=result.scalar_one_or_none()
    if not db_token or db_token.expires_at<datetime.now():
        return None
    query=select(User).where(User.id==db_token.user_id)
    res=await db.execute(query)
    return res.scalar_one_or_none()

async def update_user_info(db:AsyncSession,username:str,user_data:UserUpdateRequest):
    #**user_data.model_dump()将pydantic对象转化为字典后解包变成键=值的格式
    query=(update(User).where(User.username==username).values(**user_data.model_dump(
        exclude_none=True,
        exclude_unset=True,
    )))
    #检查更新
    result=await  db.execute(query)
    await db.commit()
    if result.rowcount==0:
        return None
    #获取更新后的值
    data=await register_user_by_username(db,username)
    return data
async def update_user_password(db:AsyncSession,username:str,password:str):
    pwd=get_password_hash(password)
    stmt=update(User).where(User.username==username).values(password=pwd)
    await db.execute(stmt)
    await db.commit()
    return




