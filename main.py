import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middleware.request_middleware import request_middleware
from routers.auth_router import router as auth_router
from routers.resource_router import router as resource_router
from routers.user_router import router as user_router


logging.basicConfig(level=logging.INFO)


app = FastAPI(
    title="Secure Learning Portal",
    description="API quản lý tài nguyên học tập bảo mật bằng JWT",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PATCH",
        "DELETE",
        "OPTIONS",
    ],
    allow_headers=[
        "Authorization",
        "Content-Type",
    ],
)


app.middleware("http")(request_middleware)


app.include_router(auth_router)
app.include_router(user_router)
app.include_router(resource_router)


@app.get("/health", tags=["System"])
def health():
    return {
        "status": "UP",
        "service": "Secure Learning Portal",
    }