from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    resume_url: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    resume_url: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCompanies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Jobs(BaseModel):
    company_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadJobs(BaseModel):
    company_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Applications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadApplications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCompanies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostJobs(BaseModel):
    company_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutJobsId(BaseModel):
    id: Union[int, float] = Field(...)
    company_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    resume_url: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    resume_url: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCompaniesIdQueryParams(BaseModel):
    """Query parameter validation for get_companies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetJobsIdQueryParams(BaseModel):
    """Query parameter validation for get_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJobsIdQueryParams(BaseModel):
    """Query parameter validation for delete_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompaniesIdQueryParams(BaseModel):
    """Query parameter validation for delete_companies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
