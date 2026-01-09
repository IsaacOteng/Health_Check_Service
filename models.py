from enum import Enum
from typing import Optional, Dict
from datetime import datetime
from pydantic import BaseModel


class ServiceStatus(str, Enum):
    UP = "up"
    DOWN = "down"


class ServiceHealth(BaseModel):
    name: str
    url: str
    status: ServiceStatus
    last_checked: datetime
    error: Optional[str] = None


class HealthResponse(BaseModel):
    status: str
    services: Dict[str, ServiceHealth]
