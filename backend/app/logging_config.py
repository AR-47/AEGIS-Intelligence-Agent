# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Logging System
# ============================================
# Structured logging using Loguru with:
# - Console output (colored, human-readable)
# - File output (JSON, machine-readable)
# - Rotating log files with retention
# - Separate error log
# ============================================

import sys
from pathlib import Path
from loguru import logger

from app.config import LOGS_DIR, get_settings


def setup_logging() -> None:
    """
    Configure the application logging system.
    
    Creates three log outputs:
    1. Console  — colored, human-readable, filtered by log level
    2. Main log — rotating JSON file for all events
    3. Error log — rotating file for ERROR+ events only
    """
    settings = get_settings()
    
    # Ensure log directory exists
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    
    # Remove default logger
    logger.remove()
    
    # ── Console Handler ──────────────────────────
    logger.add(
        sys.stderr,
        level=settings.app_log_level.upper(),
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<level>{message}</level>"
        ),
        colorize=True,
        backtrace=True,
        diagnose=settings.is_development,
    )
    
    # ── Main Log File (JSON) ─────────────────────
    logger.add(
        str(LOGS_DIR / "aegis.log"),
        level="DEBUG",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
        rotation="10 MB",        # Rotate when file reaches 10 MB
        retention="7 days",      # Keep logs for 7 days
        compression="zip",       # Compress rotated logs
        serialize=True,          # JSON format for machine parsing
        backtrace=True,
        diagnose=False,
        enqueue=True,            # Thread-safe async logging
    )
    
    # ── Error Log File ───────────────────────────
    logger.add(
        str(LOGS_DIR / "errors.log"),
        level="ERROR",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
        rotation="5 MB",
        retention="30 days",
        compression="zip",
        backtrace=True,
        diagnose=True,
        enqueue=True,
    )
    
    # ── Agent Activity Log ───────────────────────
    logger.add(
        str(LOGS_DIR / "agents.log"),
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
        rotation="10 MB",
        retention="14 days",
        compression="zip",
        filter=lambda record: "agent" in record["name"].lower(),
        enqueue=True,
    )
    
    logger.info(
        "Logging system initialized | level={} | env={} | log_dir={}",
        settings.app_log_level,
        settings.app_env,
        LOGS_DIR,
    )
