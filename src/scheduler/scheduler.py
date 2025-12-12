# src/scheduler/scheduler.py

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from src.scheduler.schedules import SCHEDULES

def start_scheduler():
    scheduler = AsyncIOScheduler()

    for job in SCHEDULES:
        scheduler.add_job(**job)

    scheduler.start()
    return scheduler
