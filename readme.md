# CRUD Operations with MongoDB and FastAPI

A simple REST API built with FastAPI and MongoDB that allows you to perform CRUD (Create, Read, Update, Delete) operations on Todo tasks.

## Features

- **Create** new todo tasks
- **Read** all tasks or specific tasks
- **Update** existing tasks
- **Delete** tasks (soft delete - marks as deleted without removing from database)
- MongoDB integration with PyMongo
- Pydantic models for data validation
- RESTful API endpoints

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **MongoDB** - NoSQL database
- **PyMongo** - Python driver for MongoDB
- **Pydantic** - Data validation using Python type hints
- **Python 3.7+**

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Anuj-P-06/Crud-with-MongoDB.git
   cd Crud-with-MongoDB
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure MongoDB**
   - Create a MongoDB Atlas account at [mongodb.com](https://www.mongodb.com/)
   - Create a new cluster and get your connection string
   - Open `configurations.py` and replace the placeholder URI with your actual MongoDB connection string:
   ```python
   uri = "mongodb+srv://your_username:your_password@your_cluster.mongodb.net/?retryWrites=true&w=majority&appName=ClusterFastAPI"
   ```

## Usage

1. **Start the server**
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the API**
   - Server runs on: `http://localhost:8000`
   - Interactive API docs: `http://localhost:8000/docs`
   - Alternative docs: `http://localhost:8000/redoc`

## API Endpoints

### Get All Tasks
```http
GET /
```
Returns all non-deleted tasks.

### Create New Task
```http
POST /
Content-Type: application/json

{
    "title": "Task Title",
    "description": "Task Description",
    "is_completed": false
}
```

### Update Task
```http
PUT /{task_id}
Content-Type: application/json

{
    "title": "Updated Title",
    "description": "Updated Description",
    "is_completed": true
}
```

### Delete Task
```http
DELETE /{task_id}
```
Performs a soft delete (marks as deleted).

## Project Structure

```
├── main.py              # FastAPI application and route handlers
├── configurations.py   # Database connection configuration
├── database/
│   ├── models.py       # Pydantic models
│   └── schemas.py      # Data serialization schemas
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Data Model

### Todo Model
```python
{
    "title": str,
    "description": str,
    "is_completed": bool (default: False),
    "is_deleted": bool (default: False),
    "updated_at": int (timestamp),
    "creation": int (timestamp)
}
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Contact

- GitHub: [@Anuj-P-06](https://github.com/Anuj-P-06)
- Project Link: [https://github.com/Anuj-P-06/Crud-with-MongoDB](https://github.com/Anuj-P-06/Crud-with-MongoDB)