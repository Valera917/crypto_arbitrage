from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Dict, Optional
from datetime import datetime
import uuid

# ============== AUTH MODELS ==============

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    alert_settings: Dict = Field(default_factory=lambda: {
        "min_spread": 0.3,
        "min_confidence": "Medium",
        "enabled_pairs": ["BTC/USDT", "ETH/USDT"],
        "alerts_enabled": True
    })

class Token(BaseModel):
    access_token: str
    token_type: str
    user_email: str

class AlertSettings(BaseModel):
    min_spread: float = 0.3
    min_confidence: str = "Medium"
    enabled_pairs: List[str] = []
    alerts_enabled: bool = True

# ============== ARBITRAGE MODELS ==============

class PriceData(BaseModel):
    exchange: str
    pair: str
    price: float
    volume: float
    timestamp: str
    bid: float
    ask: float

class ArbitrageOpportunity(BaseModel):
    id: str
    pair: str
    buy_exchange: str
    sell_exchange: str
    buy_price: float
    sell_price: float
    spread: float
    spread_percentage: float
    volume: float
    duration: int  # seconds
    confidence: str
    risk_score: float
    timestamp: str

class SystemStatistics(BaseModel):
    system_latency: float
    detection_rate: float
    risk_score: float
    active_opportunities: int
    total_detections: int
    avg_spread: float

class PriceMonitorResponse(BaseModel):
    prices: List[PriceData]
    last_update: str