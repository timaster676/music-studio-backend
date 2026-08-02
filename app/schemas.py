from pydantic import BaseModel
from typing import Optional

class StudioBase(BaseModel):
    name: str
    city: str
    address: str
    description: Optional[str] = None
    hourly_rate: float
    gear: Optional[str] = None
    rating: Optional[float] = 5.0

class StudioCreate(StudioBase):
    pass

class StudioResponse(StudioBase):
    id: int

    class Config:
        from_attributes = True

class BookingBase(BaseModel):
    studio_id: int
    user_name: str
    date_time: str
    hours: Optional[int] = 1
    total_price: Optional[float] = 0.0

class BookingCreate(BookingBase):
    pass

class BookingResponse(BookingBase):
    id: int
    status: str

    class Config:
        from_attributes = True

class ReviewBase(BaseModel):
    studio_id: int
    user_name: str
    rating: float
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    pass

class ReviewResponse(ReviewBase):
    id: int

    class Config:
        from_attributes = True
