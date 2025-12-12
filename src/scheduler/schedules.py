from src.jobs.users_list.users_list_job import users_list_job

SCHEDULES = [
    {
        "id": "users_list_every_10_minutes",
        "func": users_list_job,
        "trigger": "interval",
        "minutes": 10,
    }
]