from datetime import datetime
from typing import Optional
from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Property(Base):
    __tablename__ = "properties"
    id: Mapped[int] = mapped_column(primary_key=True)
    upid: Mapped[str] = mapped_column(String, unique=True, index=True)
    kind: Mapped[str] = mapped_column(String)  # urban / rural
    address: Mapped[str] = mapped_column(String)
    locality: Mapped[str] = mapped_column(String)
    plot_flat_no: Mapped[str] = mapped_column(String)
    deed_no: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    khasra_no: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    khewat_no: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    area: Mapped[str] = mapped_column(String)
    source_record_id: Mapped[str] = mapped_column(String)
    ownerships: Mapped[list["OwnershipEvent"]] = relationship(back_populates="property")
    encumbrances: Mapped[list["Encumbrance"]] = relationship(back_populates="property")

class OwnershipEvent(Base):
    __tablename__ = "ownership_events"
    id: Mapped[int] = mapped_column(primary_key=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("properties.id"))
    owner_name: Mapped[str] = mapped_column(String)
    owner_address: Mapped[str] = mapped_column(String)
    acquired_date: Mapped[str] = mapped_column(String)
    deed_number: Mapped[str] = mapped_column(String)
    event_type: Mapped[str] = mapped_column(String, default="Sale deed")
    is_current: Mapped[int] = mapped_column(Integer, default=0)
    property: Mapped[Property] = relationship(back_populates="ownerships")

class Encumbrance(Base):
    __tablename__ = "encumbrances"
    id: Mapped[int] = mapped_column(primary_key=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("properties.id"))
    source: Mapped[str] = mapped_column(String)  # CERSAI / MCA21
    lender: Mapped[str] = mapped_column(String)
    amount: Mapped[float] = mapped_column(Float)
    registered_date: Mapped[str] = mapped_column(String)
    status: Mapped[str] = mapped_column(String)
    reference_no: Mapped[str] = mapped_column(String)
    debtor_name: Mapped[str] = mapped_column(String)
    debtor_address: Mapped[str] = mapped_column(String)
    property: Mapped[Property] = relationship(back_populates="encumbrances")

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String, unique=True)
    password_hash: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String)
    display_name: Mapped[str] = mapped_column(String)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String)
    query: Mapped[str] = mapped_column(String)
    upid: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
