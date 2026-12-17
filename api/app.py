import os
import redis
from fastapi import FastAPI

app = FastAPI()
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)


@app.get("/")
def hello():
    count = cache.incr("hits")
    return {"message": "Hello from CallTrace!", "hits": count}
