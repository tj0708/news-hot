from fastapi import APIRouter, Depends,HTTPException,status
from sqlalchemy import null
from sqlalchemy.ext.asyncio import AsyncSession
from crud import user

from config.db_config import get_db
from crud.user import login, update_user_info, register_user_by_username, update_user_password
from models.user import User
from schemas.user import UserRequest, UserAuthResponse, UserInfoResponse, UserUpdateRequest, UserChangePwdRequest
from utils.responses import success_response
from utils.auth import get_current_user
from utils.security import verify_password

user_router = APIRouter(
    prefix="/api/user",
    tags=["user"],
)
@user_router.post("/register")
async def register_user(user_data:UserRequest,db:AsyncSession=Depends(get_db)):
    result=await user.register_user_by_username(db,user_data.username)
    if result:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="该用户已存在")
    user_result=await user.create_user(db,user_data)
    token=await user.create_token(db,user_result.id)
    response=UserAuthResponse(token=token,userInfo=UserInfoResponse.model_validate(user_result))
    return success_response(message="注册成功",data=response)
    # return {
    #     "code":200,
    #     "message":"success",
    #     "data":{
    #         "token":token,
    #         "userinfo":{
    #             "id":user_result.id,
    #             "username":user_result.username,
    #             "bio":user_result.bio,
    #             "avatar":user_result.avatar,
    #         }
    #     }
    # }
@user_router.post("/login")
async def login_user(user_data:UserRequest,db:AsyncSession=Depends(get_db)):
    response=await login(db,user_data)
    if not response:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="用户名或密码错误")
    token=await user.create_token(db,response.id)
    result=UserAuthResponse(token=token,userInfo=UserInfoResponse.model_validate(response))
    return success_response(message="登录成功",data=result)
@user_router.get("/info")
async def info_user(user_data:User=Depends(get_current_user)):
    return success_response(message="获取用户信息成功",data=UserInfoResponse.model_validate(user_data))
@user_router.put("/update")
async def update_user(user_data:UserUpdateRequest,db:AsyncSession=Depends(get_db),data:User=Depends(get_current_user)):
    response=await update_user_info(db,data.username,user_data)
    return success_response(message="用户更新成功",data=UserInfoResponse.model_validate(response))
@user_router.put("/password")
async def change_password(
        password_data:UserChangePwdRequest,
        data:User=Depends(get_current_user),
        db:AsyncSession=Depends(get_db)
):
    user_data=await register_user_by_username(db,data.username)
    #验证用户密码
    res=verify_password(password_data.old_password,user_data.password)
    if not res:
        raise HTTPException(status_code=404,detail="原密码错误")
    await update_user_password(db,data.username,password_data.new_password)
    return success_response(message="更新密码成功",data=None)