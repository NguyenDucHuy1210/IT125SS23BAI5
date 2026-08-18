import logging
import time
import uuid


logger = logging.getLogger("secure_learning_portal")


async def request_middleware(request, call_next):
    request_id = str(uuid.uuid4())

    start_time = time.perf_counter()

    response = await call_next(request)

    process_time = time.perf_counter() - start_time

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = f"{process_time:.6f}"

    logger.info(
        "request_id=%s method=%s url=%s status=%s process_time=%.6f",
        request_id,
        request.method,
        request.url.path,
        response.status_code,
        process_time,
    )

    return response