from src.main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(app="src.main:app", host="localhost", port=8080, reload=True)
