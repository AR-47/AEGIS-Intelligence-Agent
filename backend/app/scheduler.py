# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Scheduler System
# ============================================
# Centralized task scheduler using APScheduler.
# Manages all periodic data collection, agent
# execution, and maintenance tasks.
# ============================================

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.events import EVENT_JOB_ERROR, EVENT_JOB_EXECUTED
from loguru import logger

from app.config import get_settings


class AegisScheduler:
    """
    Centralized scheduler for all periodic tasks.
    
    Manages:
    - Data collection intervals (tokens, wallets, social)
    - Agent execution schedules
    - Ground truth measurements
    - Cache cleanup
    - Health checks
    """
    
    def __init__(self):
        self.scheduler = AsyncIOScheduler(
            job_defaults={
                "coalesce": True,         # Combine missed runs into one
                "max_instances": 1,        # Prevent overlapping runs
                "misfire_grace_time": 60,  # Allow 60s late execution
            },
            timezone="UTC",
        )
        self._setup_event_listeners()
    
    def _setup_event_listeners(self) -> None:
        """Attach logging listeners for job success and failure."""
        
        def on_job_executed(event):
            logger.info(
                "Scheduled job completed | job_id={} | runtime={:.2f}s",
                event.job_id,
                event.retval if event.retval else 0,
            )
        
        def on_job_error(event):
            logger.error(
                "Scheduled job failed | job_id={} | error={}",
                event.job_id,
                str(event.exception),
            )
        
        self.scheduler.add_listener(on_job_executed, EVENT_JOB_EXECUTED)
        self.scheduler.add_listener(on_job_error, EVENT_JOB_ERROR)
    
    def start(self) -> None:
        """Start the scheduler."""
        settings = get_settings()
        if not settings.scheduler_enabled:
            logger.warning("Scheduler is DISABLED by configuration")
            return
        
        self.scheduler.start()
        logger.info(
            "Scheduler started | jobs_registered={}",
            len(self.scheduler.get_jobs()),
        )
    
    def shutdown(self) -> None:
        """Gracefully shut down the scheduler."""
        if self.scheduler.running:
            self.scheduler.shutdown(wait=False)
            logger.info("Scheduler shut down")
    
    def add_interval_job(
        self,
        func,
        job_id: str,
        minutes: int = 5,
        **kwargs,
    ) -> None:
        """
        Add a job that runs at a fixed interval.
        
        Args:
            func: Async function to execute
            job_id: Unique identifier for the job
            minutes: Interval in minutes
        """
        self.scheduler.add_job(
            func,
            trigger="interval",
            minutes=minutes,
            id=job_id,
            replace_existing=True,
            **kwargs,
        )
        logger.debug("Registered interval job | id={} | every={}min", job_id, minutes)
    
    def add_cron_job(
        self,
        func,
        job_id: str,
        cron_expression: str = "*/5 * * * *",
        **kwargs,
    ) -> None:
        """
        Add a job that runs on a cron schedule.
        
        Args:
            func: Async function to execute
            job_id: Unique identifier
            cron_expression: Cron string (minute hour day month weekday)
        """
        parts = cron_expression.split()
        self.scheduler.add_job(
            func,
            trigger="cron",
            minute=parts[0],
            hour=parts[1],
            day=parts[2],
            month=parts[3],
            day_of_week=parts[4],
            id=job_id,
            replace_existing=True,
            **kwargs,
        )
        logger.debug("Registered cron job | id={} | cron={}", job_id, cron_expression)
    
    def remove_job(self, job_id: str) -> None:
        """Remove a scheduled job."""
        try:
            self.scheduler.remove_job(job_id)
            logger.debug("Removed job | id={}", job_id)
        except Exception:
            logger.warning("Job not found for removal | id={}", job_id)
    
    def get_jobs_status(self) -> list[dict]:
        """Get status of all registered jobs."""
        jobs = []
        for job in self.scheduler.get_jobs():
            jobs.append({
                "id": job.id,
                "name": job.name,
                "next_run": str(job.next_run_time) if job.next_run_time else None,
                "trigger": str(job.trigger),
            })
        return jobs
    
    @property
    def is_running(self) -> bool:
        return self.scheduler.running


# ── Singleton Instance ───────────────────────
_scheduler_instance: AegisScheduler | None = None


def get_scheduler() -> AegisScheduler:
    """Get or create the global scheduler instance."""
    global _scheduler_instance
    if _scheduler_instance is None:
        _scheduler_instance = AegisScheduler()
    return _scheduler_instance
