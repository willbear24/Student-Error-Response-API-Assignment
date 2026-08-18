from fastapi import FastAPI, Request
from app.config import settings
from app.routers import students
from app.database import engine, Base
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.utils.exceptions import AppException


app = FastAPI(
    title=settings.app_name,
    description="Student Error Handling Demo API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine) # Creates the table if it not exist

app.include_router(students.router)


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": True, "detail": exc.detail}
    )

@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    errors = [
        {"field": " -> ".join(str(l) for l in e["loc"]), "message": e["msg"]}
        for e in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"error": True, "detail": "Validation failed", "errors": errors}
        )

