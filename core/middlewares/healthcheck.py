import logging

from django.conf import settings
from django.db import connection
from django.http import JsonResponse
from django.utils.cache import add_never_cache_headers

logger = logging.getLogger(__name__)


class HealthcheckMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.live_path = getattr(settings, "HEALTHCHECK_PATH", "/health/live")
        self.ready_path = getattr(settings, "READINESS_PATH", "/health/ready")

    def __call__(self, request):
        if request.path_info == self.live_path:
            return self._response("ok")
        if request.path_info == self.ready_path:
            if self._database_ok():
                return self._response("ready")
            return self._response("unavailable", 503)
        return self.get_response(request)

    @staticmethod
    def _database_ok():
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
        except Exception:
            logger.exception("Database is unavailable")
            return False
        return True

    @staticmethod
    def _response(text, status=200):
        response = JsonResponse({"status": text}, status=status)
        add_never_cache_headers(response)
        return response
