"""Background task scheduler."""

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from datetime import datetime

from app.core import settings, logger


class TaskScheduler:
    """Background task scheduler using APScheduler."""
    
    def __init__(self):
        self.scheduler = AsyncIOScheduler()
        self.weather_station = None
        self.city = settings.default_city
    
    def set_weather_station(self, weather_station):
        """Set weather station for periodic checks."""
        self.weather_station = weather_station
        logger.info("Weather station set for scheduler")
    
    def start(self):
        """Start the scheduler."""
        if not self.weather_station:
            logger.warning("Weather station not set, scheduler may not work properly")
        
        # Add weather check job
        self.scheduler.add_job(
            func=self._check_weather_job,
            trigger=IntervalTrigger(seconds=settings.weather_check_interval),
            id='weather_check',
            name='Check weather periodically',
            replace_existing=True
        )
        
        self.scheduler.start()
        logger.info(f"Scheduler started - checking weather every {settings.weather_check_interval} seconds")
    
    def stop(self):
        """Stop the scheduler."""
        self.scheduler.shutdown()
        logger.info("Scheduler stopped")
    
    def _check_weather_job(self):
        """Job function to check weather."""
        try:
            logger.info(f"[SCHEDULED TASK] Checking weather for {self.city}")
            
            if self.weather_station:
                self.weather_station.check_weather(self.city)
            else:
                logger.error("Weather station not available")
                
        except Exception as e:
            logger.error(f"Error in scheduled weather check: {e}")
    
    def trigger_immediate_check(self):
        """Trigger an immediate weather check."""
        logger.info("Triggering immediate weather check")
        self._check_weather_job()
    
    def update_city(self, city: str):
        """Update the city for weather checks."""
        self.city = city
        logger.info(f"Weather check city updated to: {city}")


# Global scheduler instance
task_scheduler = TaskScheduler()