# User Management (CRUD) API

A simple REST API for user management on FastAPI.

## Features
- User **creation** (POST)
- Data **reading** (GET)
- Information **updating** (PUT)
- User **deletion** (DELETE)

## Technologies
- Python 3.8+
- FastAPI
- Pydantic

## Installation

### Clone the repository
```bash
git clone https://github.com/quinsaiz/user-management-api.git
cd user-management-api
```

### Create a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
```

### Install the requirements
```bash
pip install -r requirements.txt
```

## Start the development server

```bash
uvicorn main:app --reload
```