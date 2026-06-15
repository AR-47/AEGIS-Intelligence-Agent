# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Error Handling Middleware
# ============================================

from fastapi import Request, status
from fastapi.responses import JSONResponse
from loguru import logger


class AegisException(Exception):
    """Base exception for all Aegis errors."""
    
    def __init__(
        self,
        message: str = "An error occurred",
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: dict | None = None,
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class NotFoundError(AegisException):
    """Resource not found."""
    
    def __init__(self, resource: str, identifier: str):
        super().__init__(
            message=f"{resource} not found: {identifier}",
            status_code=status.HTTP_404_NOT_FOUND,
            details={"resource": resource, "identifier": identifier},
        )


class ValidationError(AegisException):
    """Input validation failed."""
    
    def __init__(self, message: str, details: dict | None = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details=details,
        )


class ExternalAPIError(AegisException):
    """External API call failed (DEX Screener, CoinGecko, etc.)."""
    
    def __init__(self, service: str, message: str):
        super().__init__(
            message=f"External API error ({service}): {message}",
            status_code=status.HTTP_502_BAD_GATEWAY,
            details={"service": service},
        )


class RateLimitError(AegisException):
    """Rate limit exceeded."""
    
    def __init__(self, service: str, retry_after: int = 60):
        super().__init__(
            message=f"Rate limit exceeded for {service}",
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            details={"service": service, "retry_after": retry_after},
        )


class AgentError(AegisException):
    """Intelligence agent failed."""
    
    def __init__(self, agent_name: str, message: str):
        super().__init__(
            message=f"Agent error ({agent_name}): {message}",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details={"agent": agent_name},
        )


# ── Exception Handlers ──────────────────────

async def aegis_exception_handler(request: Request, exc: AegisException) -> JSONResponse:
    """Handle all custom Aegis exceptions."""
    logger.warning(
        "Aegis error | status={} | message={} | path={}",
        exc.status_code,
        exc.message,
        request.url.path,
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.message,
            "details": exc.details,
        },
    )


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Catch-all for unhandled exceptions."""
    logger.exception(
        "Unhandled error | path={} | error={}",
        request.url.path,
        str(exc),
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": True,
            "message": "Internal server error",
            "details": {},
        },
    )
