# ============================================
# AEGIS LAUNCH INTELLIGENCE
# FastAPI Main Application
# ============================================
# Entry point for the entire backend.
# Initializes all components in the correct order:
# 1. Logging
# 2. Configuration
# 3. Error handlers
# 4. API routes
# 5. Scheduler
# 6. Lifecycle events (startup/shutdown)
# ============================================

from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from loguru import logger

from app import __version__, __app_name__
from app.config import get_settings, DATA_DIR, FAISS_DIR, LOGS_DIR, MODELS_DIR
from app.logging_config import setup_logging
from app.scheduler import get_scheduler
from app.api import api_router
from app.api.system import set_start_time
from app.errors import AegisException, aegis_exception_handler, unhandled_exception_handler


# ── Lifecycle Events ─────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle manager.
    Startup: Initialize all services.
    Shutdown: Gracefully clean up resources.
    """
    # ── STARTUP ──────────────────────────────
    settings = get_settings()
    
    # Initialize logging
    setup_logging()
    logger.info("=" * 60)
    logger.info("{} v{}", __app_name__, __version__)
    logger.info("=" * 60)
    logger.info("Environment: {}", settings.app_env)
    logger.info("Debug Mode: {}", settings.app_debug)
    
    # Create data directories
    for directory in [DATA_DIR, FAISS_DIR, LOGS_DIR, MODELS_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
        logger.debug("Directory ensured: {}", directory)
    
    # Record start time
    set_start_time()
    
    # Start scheduler
    scheduler = get_scheduler()
    scheduler.start()
    
    # Register placeholder heartbeat job
    async def heartbeat():
        logger.debug("♥ Heartbeat | system=alive | time={}", datetime.now(timezone.utc).isoformat())
    
    scheduler.add_interval_job(
        func=heartbeat,
        job_id="system_heartbeat",
        minutes=5,
    )
    
    logger.info("All systems initialized. Aegis is ONLINE.")
    logger.info("API docs available at http://{}:{}/docs", settings.app_host, settings.app_port)
    
    yield  # ── Application is running ────────
    
    # ── SHUTDOWN ─────────────────────────────
    logger.info("Shutting down Aegis...")
    
    # Stop scheduler
    scheduler.shutdown()
    
    # Future: Close DB connections (Stage 2)
    # Future: Close Redis connections (Stage 2)
    
    logger.info("Aegis shutdown complete. Goodbye.")


# ── Create Application ───────────────────────

def create_app() -> FastAPI:
    """
    Application factory.
    Creates and configures the FastAPI application.
    """
    settings = get_settings()
    
    app = FastAPI(
        title=__app_name__,
        description=(
            "AI-Powered Low-Cap Cryptocurrency Discovery & Intelligence Platform. "
            "Discovers promising newly launched and low-market-cap cryptocurrency "
            "projects through automated intelligence gathering and analysis."
        ),
        version=__version__,
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan,
    )
    
    # ── CORS Middleware ──────────────────────
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173",    # Vite dev server
            "http://localhost:3000",    # Alternate dev port
            "http://127.0.0.1:5173",
            "http://127.0.0.1:3000",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # ── Request Logging Middleware ────────────
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        start = datetime.now(timezone.utc)
        response = await call_next(request)
        duration = (datetime.now(timezone.utc) - start).total_seconds()
        
        # Only log non-health endpoints to avoid noise
        if request.url.path != "/api/v1/system/health":
            logger.info(
                "{} {} | status={} | duration={:.3f}s",
                request.method,
                request.url.path,
                response.status_code,
                duration,
            )
        
        return response
    
    # ── Exception Handlers ───────────────────
    app.add_exception_handler(AegisException, aegis_exception_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)
    
    # ── API Routes ───────────────────────────
    app.include_router(api_router)
    
    # ── Root Endpoint ────────────────────────
    @app.get("/", tags=["Root"])
    async def root():
        return {
            "name": __app_name__,
            "version": __version__,
            "status": "online",
            "docs": "/docs",
            "api": "/api/v1",
        }
    
    return app


# ── Application Instance ─────────────────────
app = create_app()
