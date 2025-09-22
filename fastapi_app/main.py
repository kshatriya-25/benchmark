import asyncio
from fastapi import FastAPI

app = FastAPI()

@app.get("/sleep")
async def sleep():
    await asyncio.sleep(0.1)  
    return {"msg": "done"}
