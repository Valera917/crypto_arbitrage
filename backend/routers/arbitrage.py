from fastapi import APIRouter, Depends, Request
from typing import List
from datetime import datetime, timezone

from models import (
    User, PriceData, ArbitrageOpportunity,
    SystemStatistics, PriceMonitorResponse
)
from utils.auth_utils import get_current_user
from config import EXCHANGES, TRADING_PAIRS

router = APIRouter()

@router.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "Crypto Arbitrage Monitoring System API",
        "status": "operational"
    }

@router.get("/prices", response_model=PriceMonitorResponse)
async def get_prices(
        request: Request,
        current_user: User = Depends(get_current_user)
):
    """Get current prices across all exchanges"""
    price_service = request.app.state.price_service

    prices = price_service.get_prices()
    return {
        "prices": [PriceData(**data) for data in prices],
        "last_update": datetime.now(timezone.utc).isoformat()
    }

@router.get("/opportunities", response_model=List[ArbitrageOpportunity])
async def get_opportunities(
        request: Request,
        current_user: User = Depends(get_current_user)
):
    """Get arbitrage opportunities filtered by user preferences"""
    price_service = request.app.state.price_service
    user_settings = current_user.alert_settings

    # Get all opportunities
    all_opportunities = price_service.get_opportunities()

    # Filter based on user settings
    filtered_opps = []
    for opp in all_opportunities:
        # Check if pair is enabled
        enabled_pairs = user_settings.get("enabled_pairs", [])
        if enabled_pairs and opp["pair"] not in enabled_pairs:
            continue

        # Check minimum spread threshold
        min_spread = user_settings.get("min_spread", 0)
        if opp["spread_percentage"] < min_spread:
            continue

        # Check confidence level
        min_confidence = user_settings.get("min_confidence", "Low")
        confidence_order = {"Low": 0, "Medium": 1, "High": 2}
        opp_confidence = confidence_order.get(opp["confidence"], 0)
        min_confidence_level = confidence_order.get(min_confidence, 0)

        if opp_confidence < min_confidence_level:
            continue

        filtered_opps.append(opp)

    return [ArbitrageOpportunity(**opp) for opp in filtered_opps]

@router.get("/statistics", response_model=SystemStatistics)
async def get_statistics(
        request: Request,
        current_user: User = Depends(get_current_user)
):
    """Get system performance statistics"""
    price_service = request.app.state.price_service

    stats = price_service.get_statistics()
    return SystemStatistics(**stats)

@router.get("/exchanges")
async def get_exchanges(current_user: User = Depends(get_current_user)):
    """Get list of supported exchanges"""
    return {
        "exchanges": EXCHANGES,
        "count": len(EXCHANGES)
    }

@router.get("/pairs")
async def get_pairs(current_user: User = Depends(get_current_user)):
    """Get list of monitored trading pairs"""
    return {
        "pairs": TRADING_PAIRS,
        "count": len(TRADING_PAIRS)
    }