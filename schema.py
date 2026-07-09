from pydantic import BaseModel, Field
from typing import Optional, Any, Literal

class CreateResponse(BaseModel):
    status_code : int
    message : str
    data : Optional[Any] = None
    errors : Optional[Any] = None
    time_stamp: str
    path: str

class CreateMenu(BaseModel):
    dish_code: str = Field(..., min_length= 1)
    dish_name: str = Field(..., min_length= 1)
    calorie_count: int = Field(gt=0)
    price: float = Field(gt=0)
    status: Optional[Literal["AVAILABLE","OUT_OF_STOCK"]] = "AVAILABLE"

class UpdateMenu(BaseModel):
    dish_name: str = Field(..., min_length= 1)
    calorie_count: int = Field(gt=0)
    price: float = Field(gt=0)
    status: Optional[Literal["AVAILABLE","OUT_OF_STOCK"]] = "AVAILABLE"

