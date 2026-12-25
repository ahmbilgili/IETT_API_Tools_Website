import hmac
import logging
import os

from flask import Blueprint, abort, jsonify, request

from scripts import announcements

health_bp = Blueprint("health", __name__)


@health_bp.route("/health/soap", methods=["GET"])
def soap_health_handler():
    """Calls the announcements SOAP endpoint the same way the Announcements page does.

    Used by the hourly monitor in AWS_CDK/soap_monitor. Disabled unless
    HEALTH_CHECK_TOKEN is set.
    """
    token = os.getenv("HEALTH_CHECK_TOKEN")
    given = request.headers.get("X-Health-Token", "")
    if not token or not hmac.compare_digest(given.encode(), token.encode()):
        abort(404)

    try:
        response = announcements.soap_call()
        healthy = bool(response) and bool(announcements.soap_response_to_list(response))
    except Exception:
        # Logged only: the message can contain the proxy address.
        logging.exception("SOAP health check failed")
        healthy = False

    if healthy:
        return jsonify(status="ok")
    return jsonify(status="unhealthy"), 503
