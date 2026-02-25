# Task Management System (Flask + MySQL)

## Features
- REST API
- Indexed MySQL queries
- Pagination support
- Optimized filtering
- Clean architecture
- Scalable design

## Setup

1. Clone repository
2. Create virtual environment
3. Install requirements
4. Setup MySQL using schema.sql
5. Run application

## Run

python run.py

Server runs at:
http://127.0.0.1:5000/api

## API Endpoints

POST   /api/users  
POST   /api/tasks  
GET    /api/tasks  
PUT    /api/tasks/<id>  
DELETE /api/tasks/<id>