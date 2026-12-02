from rest_framework.views import exception_handler, Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)

# Hata mesajlarını tek yerden yönetmek ve tüm hataları aynı formatta döndürmek için özel bir exception handler oluşturuyoruz.
# We create a custom exception handler to manage error messages in one place and return all errors in the same format.
def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return Response(
            {
                "error": {
                    "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                    "detail": "An unexpected server error occurred.",
                    "fields": None,
                }
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    # Expected API error (400/401/403/404, ...): keep DRF's real message.
    data = response.data
    if isinstance(data, dict) and "detail" in data:
        detail, fields = data["detail"], None
    else:
        detail, fields = "Validation error.", data

    logger.warning(f"{response.status_code} {type(exc).__name__}: {detail}")
    response.data = {
        "error": {
            "status_code": response.status_code,
            "detail": detail,
            "fields": fields,
        }
    }
    return response
