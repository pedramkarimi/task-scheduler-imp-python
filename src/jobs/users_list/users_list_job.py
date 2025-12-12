from src.db.session import SessionLocal
from .models import User

def users_list_job():
    print(">>> Running task scheduler: Fetching users")
    db = SessionLocal()
    try:
        users = db.query(User).all()
        print(f"Total {len(users)} users:")
        for u in users:
            print(f"- {u.id} | {u.email} | {u.name} {u.family}")
    finally:
        db.close()