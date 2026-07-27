# Task Manager Backend API

A lightweight, high-performance REST API for managing tasks. Built with **FastAPI**, **SQLModel**, and **SQLite**, it provides complete CRUD (Create, Read, Update, Delete) functionality with automated CORS support for easy integration with frontend frameworks like React.

---

## Tech Stack

- **Framework:** FastAPI
- **ORM:** SQLModel (combines Pydantic and SQLAlchemy)
- **Database:** SQLite
- **ASGI Server:** Uvicorn

---

## Getting Started

### 1. Prerequisites
Ensure you have Python 3.9+ installed on your machine.

### 2. Installation
Clone the repository and install the required dependencies:

```bash
pip install fastapi "uvicorn[standard]" sqlmodel
