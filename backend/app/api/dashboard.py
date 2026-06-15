# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Dashboard Data Endpoints
# ============================================

from datetime import datetime, timezone
from fastapi import APIRouter

from app.utils import (
    DEFAULT_SCORE_WEIGHTS,
    PAPER_TRADE_INITIAL_CAPITAL,
    AGENT_TYPES,
)

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/overview", summary="Dashboard Overview")
async def dashboard_overview():
    """
    System overview stats for the main dashboard.
    Returns key metrics at a glance.
    """
    # Placeholder data — will connect to real DB in Stage 2+
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tokens": {
            "total_tracked": 0,
            "new_24h": 0,
            "active": 0,
        },
        "opportunities": {
            "total_active": 0,
            "exceptional": 0,
            "strong": 0,
            "moderate": 0,
        },
        "signals": {
            "generated_24h": 0,
            "bullish": 0,
            "bearish": 0,
            "warnings": 0,
        },
        "market": {
            "top_narrative": None,
            "market_sentiment": None,
        },
        "paper_portfolio": {
            "initial_capital": PAPER_TRADE_INITIAL_CAPITAL,
            "current_value": PAPER_TRADE_INITIAL_CAPITAL,
            "pnl": 0.0,
            "pnl_percent": 0.0,
            "open_positions": 0,
        },
        "scoring_weights": DEFAULT_SCORE_WEIGHTS,
        "active_agents": AGENT_TYPES,
    }


@router.get("/live", summary="Live Data Feed")
async def live_data():
    """
    Real-time opportunity feed.
    Will be upgraded to WebSocket in Stage 19.
    """
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "opportunities": [],
        "recent_signals": [],
        "recent_trades": [],
    }
