# Task Tracker API

Небольшой учебный backend-проект на FastAPI для управления задачами.

## Функционал

- GET /health — проверка работы сервиса
- POST /tasks — создать задачу
- GET /tasks — получить список задач
- GET /tasks/{id} — получить задачу по id
- POST /tasks/{id}/done — отметить задачу как выполненную
- DELETE /tasks/{id} — удалить задачу
- GET /tasks/stats — получить статистику по задачам

## Модель задачи

```json
{
  "id": 1,
  "title": "Buy milk",
  "priority": 3,
  "status": "todo"
}