# Task Tracker API

Небольшой учебный backend-проект на FastAPI для управления задачами.

## Функционал

# Task Tracker API

Simple backend API built with FastAPI.

## Features

- Create task
- Get all tasks
- Get task by id
- Update task (PATCH)
- Mark task as done
- Delete task
- Get stats

## Tech

- FastAPI
- Pydantic
- Pytest

## Run

```bash
uvicorn main:app --reload

## Модель задачи

```json
{
  "id": 1,
  "title": "Buy milk",
  "priority": 3,
  "status": "todo"
}