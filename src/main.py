# src/main.py
import asyncio
from src.scheduler.scheduler import start_scheduler


async def _run() -> None:
    scheduler = start_scheduler()
    print("✅ Scheduler started")
    print("✅ Jobs:", [j.id for j in scheduler.get_jobs()])  

    try:
        await asyncio.Event().wait()  
    except asyncio.CancelledError:
        pass
    finally:
        try:
            scheduler.shutdown(wait=False)
        except Exception:
            pass
        print("🛑 Scheduler stopped")



def main() -> None:
    try:
        asyncio.run(_run())
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()