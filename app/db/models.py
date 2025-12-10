from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime, text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Municipality(Base):
    __tablename__ = "municipalities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    province = Column(String, nullable=True)
    center_lat = Column(Float, nullable=True)
    center_lng = Column(Float, nullable=True)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    auth0_sub = Column(String, unique=True, index=True, nullable=False)
    role = Column(String, nullable=False, default="citizen")
    municipality_id = Column(Integer, ForeignKey("municipalities.id"), nullable=True)

    municipality = relationship("Municipality")


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    municipality_id = Column(Integer, ForeignKey("municipalities.id"), nullable=True)
    type = Column(String, nullable=False)
    description = Column(String, nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    status = Column(String, nullable=False, server_default=text("'reported'"))
    media_url = Column(String, nullable=True)
    occurred_at = Column(DateTime(timezone=True), server_default=text("now()"))
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))
    updated_at = Column(DateTime(timezone=True), server_default=text("now()"))
    is_anonymized = Column(Boolean, nullable=False, server_default=text("false"))

    user = relationship("User")
    municipality = relationship("Municipality")
