
# Support Tickets Api

This project's purpose is to practice and utilize fastapi to handle tickets.

## Install

Simply clone the repository

## Run and Test

```
python -m pytest -v
```

## Endpoints Overview

| Method | Endpoint | Description | Success Status |
| :--- | :--- | :--- | :--- |
| `POST` | `/tickets` | Create a new ticket (supports idempotency) | `201 Created` |
| `GET` | `/tickets` | List all tickets (optionally filtered by status) | `200 OK` |
| `GET` | `/tickets/{ticket_id}` | Retrieve a single ticket by ID | `200 OK` |
| `PUT` | `/tickets/{ticket_id}` | Replace an existing ticket | `200 OK` |
| `POST` | `/tickets/{ticket_id}/close` | Mark a ticket as closed | `200 OK` |
| `DELETE` | `/tickets/{ticket_id}` | Delete a ticket by ID | `204 No Content` |