

from storage.db import init_db
from services.tasks_services import create_task
from storage.tasks_storage import get_all_tasks_db

init_db()
tasks_storage = create_task({"title":"buy milk", "priority":1})

print(tasks_storage)

print(get_all_tasks_db())