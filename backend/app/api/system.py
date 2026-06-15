# ============================================
# AEGIS LAUNCH INTELLIGENCE
# System / Health Endpoints
# ============================================

import platform
from datetime import datetime, timezone

from fastapi import APIRouter
from loguru import logger

from app import __version__, __app_name__
from app.config import get_settings
from app.scheduler import get_scheduler

router = APIRouter(prefix="/system", tags=["System"])

# Track application start time
_start_time: datetime | None = None


def set_start_time() -> None:
    """Called at app startup to record start time."""
    global _start_time
    _start_time = datetime.now(timezone.utc)


@router.get("/health", summary="Health Check")
async def health_check():
    """
    Basic health check endpoint.
    Returns 200 if the server is running.
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@router.get("/status", summary="System Status")
async def system_status():
    """
    Detailed system status including uptime,
    configuration, and component health.
    """
    settings = get_settings()
    scheduler = get_scheduler()
    
    now = datetime.now(timezone.utc)
    uptime_seconds = (now - _start_time).total_seconds() if _start_time else 0
    
    # Format uptime as human-readable
    hours, remainder = divmod(int(uptime_seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    uptime_str = f"{hours}h {minutes}m {seconds}s"
    
    return {
        "app_name": __app_name__,
        "version": __version__,
        "environment": settings.app_env,
        "debug": settings.app_debug,
        "uptime": uptime_str,
        "uptime_seconds": round(uptime_seconds, 1),
        "started_at": _start_time.isoformat() if _start_time else None,
        "current_time": now.isoformat(),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "components": {
            "backend": "running",
            "scheduler": "running" if scheduler.is_running else "stopped",
            "database": "not_configured",     # Updated in Stage 2
            "redis": "not_configured",         # Updated in Stage 2
            "ai_engine": "not_configured",     # Updated in Stage 12
        },
    }


@router.get("/agents", summary="Agent Statuses")
async def agent_statuses():
    """
    Status of all intelligence agents and scheduled jobs.
    """
    scheduler = get_scheduler()
    
    return {
        "scheduler_running": scheduler.is_running,
        "registered_jobs": scheduler.get_jobs_status(),
        "agents": {
            # Populated as agents are built in later stages
            "sentiment": {"status": "not_built", "stage": 13},
            "narrative": {"status": "not_built", "stage": 14},
            "social_growth": {"status": "not_built", "stage": 15},
            "smart_money": {"status": "not_built", "stage": 7},
            "whale": {"status": "not_built", "stage": 8},
            "scam": {"status": "not_built", "stage": 16},
            "liquidity": {"status": "not_built", "stage": 17},
            "low_cap": {"status": "not_built", "stage": 5},
        },
    }


@router.post("/agents/{agent_name}/trigger", summary="Trigger Agent Manually")
async def trigger_agent(agent_name: str):
    """
    Manually trigger an agent run (placeholder for later stages).
    """
    logger.info("Manual agent trigger requested | agent={}", agent_name)
    
    # Placeholder — will be implemented as agents are built
    return {
        "message": f"Agent '{agent_name}' trigger queued",
        "status": "not_implemented",
        "note": "Agent system will be available in later stages",
    }
