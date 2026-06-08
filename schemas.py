from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Notes(BaseModel):
    user_id: int
    title: Optional[str]=None
    body: Optional[str]=None
    is_pinned: int
    is_archived: int
    is_deleted: int
    deleted_at_dt: Optional[Any]=None
    tag_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadNotes(BaseModel):
    user_id: int
    title: Optional[str]=None
    body: Optional[str]=None
    is_pinned: int
    is_archived: int
    is_deleted: int
    deleted_at_dt: Optional[Any]=None
    tag_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: int
    name: str
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: int
    name: str
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserPreferences(BaseModel):
    user_id: int
    theme: str
    font_size: str
    default_sort: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserPreferences(BaseModel):
    user_id: int
    theme: str
    font_size: str
    default_sort: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostNotes(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: Optional[str]=None
    body: Optional[str]=None
    is_pinned: Union[int, float] = Field(...)
    is_archived: Union[int, float] = Field(...)
    is_deleted: Union[int, float] = Field(...)
    deleted_at_dt: Optional[str]=None
    tag_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: Optional[str]=None
    body: Optional[str]=None
    is_pinned: Union[int, float] = Field(...)
    is_archived: Union[int, float] = Field(...)
    is_deleted: Union[int, float] = Field(...)
    deleted_at_dt: Optional[str]=None
    tag_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=50)
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=50)
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserPreferences(BaseModel):
    user_id: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=10)
    font_size: str = Field(..., max_length=10)
    default_sort: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserPreferencesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=10)
    font_size: str = Field(..., max_length=10)
    default_sort: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
