from typing import Optional, Any, Dict
from pydantic import BaseModel, ConfigDict


class Schedule(BaseModel):
    id: int
    name: Optional[str] = None
    timeZone: Optional[str] = None
    isDefault: Optional[bool] = None
    data: Optional[Dict[str, Any]] = None

    model_config = ConfigDict(extra="allow")