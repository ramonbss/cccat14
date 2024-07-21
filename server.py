import uvicorn
from src.infra.controller.main_controller import fast_api_adapter

if __name__ == "__main__":
    # uvicorn.run(app="src.api:app", host="localhost", port=8080, reload=True)
    fast_api_adapter.listen(8080)
