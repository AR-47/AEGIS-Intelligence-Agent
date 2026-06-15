# ============================================
# AEGIS LAUNCH INTELLIGENCE
# API Router
# ============================================

from fastapi import APIRouter
from app.api.system import router as system_router
from app.api.dashboard import router as dashboard_router

# ── Root API Router ──────────────────────────
api_router = APIRouter(prefix="/api/v1")

# ── Include Sub-Routers ─────────────────────
api_router.include_router(system_router)
api_router.include_router(dashboard_router)

# Future routers (uncomment as stages are built):
# from app.api.tokens import router as tokens_router
# from app.api.wallets import router as wallets_router
# from app.api.opportunities import router as opportunities_router
# from app.api.signals import router as signals_router
# from app.api.paper_trades import router as paper_trades_router
# from app.api.intelligence import router as intelligence_router
# from app.api.analytics import router as analytics_router
#
# api_router.include_router(tokens_router)
# api_router.include_router(wallets_router)
# api_router.include_router(opportunities_router)
# api_router.include_router(signals_router)
# api_router.include_router(paper_trades_router)
# api_router.include_router(intelligence_router)
# api_router.include_router(analytics_router)
