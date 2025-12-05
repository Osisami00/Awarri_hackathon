
from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP, ForeignKey, Enum, JSON, UniqueConstraint
from sqlalchemy.sql import func
from .database import Base
import enum

class TransactionType(enum.Enum):
    fund = "fund"
    transfer = "transfer"
    airtime = "airtime"
    data = "data"
    bet = "bet"
    win = "win"

class TransactionStatus(enum.Enum):
    pending = "pending"
    success = "success"
    failed = "failed"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, nullable=True)
    phone = Column(String(20), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Wallet(Base):
    __tablename__ = "wallet"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    balance = Column(DECIMAL(12,2), default=0.00)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    type = Column(Enum(TransactionType), nullable=False)
    amount = Column(DECIMAL(12,2), nullable=False)
    status = Column(Enum(TransactionStatus), default=TransactionStatus.pending)
    reference = Column(String(100), nullable=True)
    meta = Column(JSON, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

class AirtimeOrder(Base):
    __tablename__ = "airtime_orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    network = Column(String(50), nullable=False)
    phone = Column(String(20), nullable=False)
    amount = Column(DECIMAL(12,2), nullable=False)
    status = Column(Enum(TransactionStatus), default=TransactionStatus.pending)
    external_reference = Column(String(100), nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

class DataOrder(Base):
    __tablename__ = "data_orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    network = Column(String(50), nullable=False)
    plan = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    amount = Column(DECIMAL(12,2), nullable=False)
    status = Column(Enum(TransactionStatus), default=TransactionStatus.pending)
    external_reference = Column(String(100), nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Bet(Base):
    __tablename__ = "bets"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    game_type = Column(String(100), nullable=False)
    amount = Column(DECIMAL(12,2), nullable=False)
    odds = Column(DECIMAL(12,2), nullable=False)
    potential_win = Column(DECIMAL(12,2), nullable=False)
    result = Column(Enum(TransactionStatus), default=TransactionStatus.pending)
    created_at = Column(TIMESTAMP, server_default=func.now())

class WalletTransfer(Base):
    __tablename__ = "wallet_transfers"
    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    receiver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(DECIMAL(12,2), nullable=False)
    status = Column(Enum(TransactionStatus), default=TransactionStatus.success)
    created_at = Column(TIMESTAMP, server_default=func.now())
