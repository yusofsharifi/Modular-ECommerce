from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BannerBase(BaseModel):
    title: str
    image_url: str
    link: Optional[str]
    position: int
    is_active: bool = True
    start_date: Optional[datetime]
    end_date: Optional[datetime]

class BannerCreate(BannerBase):
    pass

class BannerUpdate(BaseModel):
    title: Optional[str]
    image_url: Optional[str]
    link: Optional[str]
    position: Optional[int]
    is_active: Optional[bool]
    start_date: Optional[datetime]
    end_date: Optional[datetime]

class BannerOut(BannerBase):
    id: int

    class Config:
        orm_mode = True