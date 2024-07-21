from typing import Any, Callable
from fastapi import FastAPI, HTTPException, Request
from src.infra.http.htttp_server import HttpServer
from fastapi.responses import JSONResponse, Response
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FastApiAdapter(HttpServer):
    def __init__(self) -> None:
        super().__init__()
        self.app = FastAPI()

    def register(self, method: str, url: str, callback: Callable, **params):

        async def wrapper(request: Request):
            try:
                logger.info(f"Request: {request}")
                body = (
                    await request.json()
                    if request.method == "POST"
                    else request.query_params
                )
                if not body:
                    body = request.path_params
                logger.info(f"Body: {body}")
                callback_output = await callback(body)
                logger.info(f"Callback output: {callback_output}")
                return callback_output
            except Exception as e:
                logger.error(f"Api error: {e}")
                return JSONResponse({"detail": str(e)}, status_code=422)

        print("Function registered")
        self.app.add_api_route(url, wrapper, methods=[method.upper()], **params)

    async def search_items(self, request: Request):
        query_params = await request.json()
        return JSONResponse(content={"query": dict()})

    def listen(self, port: int):
        import uvicorn

        uvicorn.run(
            self.app,
            host="localhost",
            port=port,
            log_level="debug",
        )
