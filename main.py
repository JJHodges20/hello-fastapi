"""
Exercise: My First FastAPI
Module 4 — FastAPI
"""

from fastapi import FastAPI
from pydantic import BaseModel


# Create the FastAPI application
app = FastAPI(
    title="My First API",
    description="A simple FastAPI project demonstrating basic endpoints.",
    version="1.0.0",
)


# ============================================================
# Request Models
# ============================================================

class EchoRequest(BaseModel):
    """Data expected by the POST /echo endpoint."""

    message: str
    shout: bool = False


# ============================================================
# GET /
# Basic endpoint
# ============================================================

@app.get("/")
def home():
    """Return a welcome message."""

    return {
        "message": "Welcome to my first API"
    }


# ============================================================
# GET /about
# Returns basic information about the developer
# ============================================================

@app.get("/about")
def about():
    """Return information about the developer and project."""

    return {
        "name": "Josh",
        "module": "Module 4",
        "fun_fact": "My favorite color is green."
    }


# ============================================================
# GET /greet/{name}
# Demonstrates a path parameter
# ============================================================

@app.get("/greet/{name}")
def greet(name: str):
    """Return a personalized greeting."""

    return {
        "message": f"Hello, {name}!"
    }


# ============================================================
# POST /echo
# Demonstrates a JSON request body and Pydantic validation
# ============================================================

@app.post("/echo")
def echo(request: EchoRequest):
    """
    Return the submitted message.

    If shout is True, return the message in uppercase.
    """

    message = request.message

    if request.shout:
        message = message.upper()

    return {
        "message": message,
        "shout": request.shout
    }