import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse

from app.api.routes import api_router
from app.core.config import settings

logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(api_router)

from starlette.responses import JSONResponse


@app.exception_handler(Exception)
async def validation_exception_handler(request, err):
    base_error_message = f"Failed to execute: {request.method}: {request.url}"
    print(f"Validation exception handler: {base_error_message} Detail: {err}")

    # Evita retornar uma tupla como string, que pode quebrar o JSON
    return JSONResponse(
        status_code=400,
        content={
            "error": {
                "code": "UNHANDLED_EXCEPTION",
                "message": base_error_message,
                "details": str(err) if isinstance(err, str) else repr(err),
            }
        },
        media_type="application/json",
    )


if __name__ == "__main__":
    if settings.ENVIRONMENT == "development":
        import uvicorn

        uvicorn.run(
            "app.main:app", host="0.0.0.0", port=8000, debug="True", reload=True
        )
