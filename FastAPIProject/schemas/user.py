from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class UserRequest(BaseModel):
    username: str
    password: str


class UserInfoResponseBase(BaseModel):
    nickname: Optional[str] = Field(None, max_length=50, description="nickname")
    avatar: Optional[str] = Field(None, max_length=255, description="avatar url")
    gender: Optional[str] = Field(None, max_length=10, description="gender")
    bio: Optional[str] = Field(None, max_length=500, description="bio")


class UserInfoResponse(UserInfoResponseBase):
    id: int
    username: str
    # model config
    model_config = ConfigDict(
        from_attributes=True
    )


class UserAuthResponse(BaseModel):
    token: str
    user_info: UserInfoResponse = Field(..., alias="userInfo")
    # model config
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )


class UserUpdateRequest(BaseModel):
    nickname: Optional[str] = Field(None, max_length=50, description="nickname")
    avatar: Optional[str] = Field(None, max_length=255, description="avatar url")
    gender: Optional[str] = Field(None, max_length=10, description="gender")
    bio: Optional[str] = Field(None, max_length=500, description="bio")
    phone: Optional[str] = Field(None, description="phone")

class UserChangePwdRequest(BaseModel):
    old_password: str= Field(..., alias="oldPassword",description="旧密码")
    new_password: str= Field(..., alias="newPassword",description="新密码")