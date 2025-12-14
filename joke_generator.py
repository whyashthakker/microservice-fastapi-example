#!/usr/bin/env python3
"""
FastAPI joke generator that returns a random joke via HTTP API.
"""

import random
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Joke Generator API", description="A simple API that returns random jokes")


class JokeResponse(BaseModel):
    joke: str


def get_random_joke():
    """Returns a random joke from the collection."""
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!",
        "Why don't eggs tell jokes? They'd crack each other up!",
        "What do you call a fake noodle? An impasta!",
        "Why did the math book look so sad? Because it had too many problems!",
        "What do you call a bear with no teeth? A gummy bear!",
        "Why don't programmers like nature? It has too many bugs!",
        "How do you organize a space party? You planet!",
        "Why did the coffee file a police report? It got mugged!",
        "What's the best thing about Switzerland? I don't know, but the flag is a big plus!",
        "Why did the computer keep sneezing? It has a virus!"
    ]
    
    return random.choice(jokes)


@app.get("/", response_model=JokeResponse)
async def root():
    """Root endpoint that returns a random joke."""
    return {"joke": get_random_joke()}


@app.get("/joke", response_model=JokeResponse)
async def get_joke():
    """Endpoint that returns a random joke."""
    return {"joke": get_random_joke()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

