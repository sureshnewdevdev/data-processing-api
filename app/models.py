from sqlalchemy import Column, DateTime, Integer, String, func

from app.database import Base


class DataRecord(Base):
    """Example table representing a unit of processed data."""

    __tablename__ = "data_records"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    value = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
