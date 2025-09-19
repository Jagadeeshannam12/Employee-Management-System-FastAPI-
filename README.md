# Employee Management System (FastAPI)

A simple Employee Management System built with FastAPI, SQLAlchemy, and MySQL.

## Features

- Add, view, update, and delete employees
- MySQL database integration
- Pydantic schema validation

## Requirements

- Python 3.8+
- MySQL server

## Setup

1. **Clone the repository:**
   ```sh
   git clone https://github.com/yourusername/employee-management-fastapi.git
   cd employee-management-fastapi
   ```

2. **Create a virtual environment and activate it:**
    python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```sh
   pip install fastapi uvicorn sqlalchemy pymysql pydantic
   ```

4. **Configure your MySQL database:**
   - Update the `DATABASE_URL` in `database.py` with your MySQL credentials.

5. **Run the application:**
   ```sh
   uvicorn main:app --reload
   ```

6. **Access the API docs:**
   - Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser.
  
## Project Structure

```
Employee Management System (HR)_fast_api/
│
├── main.py
├── database.py
├── model.py
├── schema.py
├── requirements.txt
├── README.md
