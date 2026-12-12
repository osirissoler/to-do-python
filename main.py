import os
import uvicorn

from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World!"}


if __name__ == "__main__":
    port = int(os.getenv("PORT", "3000"))

    uvicorn.run("main:app", port=port, reload=True)