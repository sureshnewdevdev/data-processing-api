from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DataRecordBase(BaseModel):
    name: str
    value: str | None = None


class DataRecordCreate(DataRecordBase):
    pass


class DataRecordRead(DataRecordBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
