FAST_API — Todo List REST API

A RESTful Todo List API built with FastAPI and PostgreSQL, deployed on Render.com. Supports full CRUD operations and was tested end-to-end using Postman.

🚀 Live Demo

[Add your Render live URL here]

🛠 Tech Stack
FastAPI – Python web framework for building the REST API
PostgreSQL – Relational database for persistent storage
SQLAlchemy – ORM for database models and queries
Pydantic – Request/response data validation
Render.com – Cloud hosting and deployment
Postman – API testing and endpoint validation
📂 Project Structure
FAST_API/
├── main.py          # App entry point, route definitions
├── model.py         # Database models (SQLAlchemy)
├── schema.py         # Pydantic schemas for request/response validation
├── DB.py             # Database connection/session setup
├── requirements.txt  # Project dependencies
📌 API Endpoints
Method	Endpoint	Description
GET	/todos	Get all todo items
GET	/todos/{id}	Get a single todo by ID
POST	/todos	Create a new todo
PUT	/todos/{id}	Update an existing todo
DELETE	/todos/{id}	Delete a todo

⚠️ Update this table to match your actual routes in main.py before publishing.

⚙️ Running Locally
bash
# Clone the repo
git clone https://github.com/RANJITH08/FAST_API.git
cd FAST_API

# Install dependencies
pip install -r requirements.txt

# Set up environment variables (PostgreSQL connection string, etc.)
# e.g. create a .env file with:
# DATABASE_URL=postgresql://user:password@host:port/dbname

# Run the app
uvicorn main:app --reload

The API will be available at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

🧪 Testing

All endpoints were tested using Postman, covering full CRUD operations (Create, Read, Update, Delete) before deployment.

📈 What I Learned
Building and structuring a REST API with FastAPI
Connecting and managing a PostgreSQL database with SQLAlchemy
Writing Pydantic schemas for request/response validation
Deploying a Python backend to production on Render
API testing and debugging with Postman
