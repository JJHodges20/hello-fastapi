# My First FastAPI

A simple REST API built with **FastAPI** and **Python**. This project introduces the fundamentals of creating API endpoints, working with path parameters and JSON request bodies, and using FastAPI's automatic data validation and Swagger documentation.

## Features

The API includes four endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns a welcome message |
| GET | `/about` | Returns information about the developer and current module |
| GET | `/greet/{name}` | Returns a personalized greeting using a path parameter |
| POST | `/echo` | Returns a submitted message and optionally converts it to uppercase |

## POST `/echo`

The `/echo` endpoint accepts a JSON request body:

```json
{
  "message": "FastAPI is pretty cool",
  "shout": true
}
```

If `shout` is `true`, the message is returned in uppercase:

```json
{
  "message": "FASTAPI IS PRETTY COOL",
  "shout": true
}
```

The request body is validated automatically using a **Pydantic model**.

## Technologies

- Python
- FastAPI
- Uvicorn
- Pydantic

## Installation

Install the required packages:

```powershell
pip install -r requirements.txt
```

## Running the API

Start the development server with automatic reloading:

```powershell
uvicorn main:app --reload
```

The API will run locally at:

```text
http://127.0.0.1:8000
```

## Swagger Documentation

FastAPI automatically generates interactive API documentation.

With the server running, open:

```text
http://127.0.0.1:8000/docs
```

Swagger UI can be used to view and test all four endpoints directly from the browser.

## Validation

FastAPI and Pydantic automatically validate incoming request data.

Sending invalid data to `/echo` will result in a validation error response rather than causing the application to crash.

## Purpose

This project provides introductory experience building a REST API with FastAPI, including routing, HTTP methods, path parameters, request bodies, automatic validation, and interactive API documentation.