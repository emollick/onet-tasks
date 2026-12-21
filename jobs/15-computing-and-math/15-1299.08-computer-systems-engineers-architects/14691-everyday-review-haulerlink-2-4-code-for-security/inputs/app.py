"""HaulerLink API - application setup.

Production runs under gunicorn behind nginx:  gunicorn "app:create_app()"
"""
import logging
import os
from datetime import timedelta

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

import auth
import db
import sync
import tickets

__version__ = "2.4.0-rc2"

log = logging.getLogger("haulerlink")


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.update(
        # no default on purpose, the service should not start without it
        SECRET_KEY=os.environ["HL_SECRET_KEY"],
        DB_PATH=os.environ.get("HL_DB_PATH", "/var/lib/haulerlink/haulerlink.db"),
        PHOTO_DIR=os.environ.get("HL_PHOTO_DIR", "/var/lib/haulerlink/photos"),
        BASE_URL=os.environ.get("HL_BASE_URL", "https://tickets.stonycreekscale.com"),
        SMTP_HOST=os.environ.get("HL_SMTP_HOST", "localhost"),
        MAX_CONTENT_LENGTH=8 * 1024 * 1024,
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=timedelta(hours=12),
    )

    app.teardown_appcontext(db.close_db)
    app.register_blueprint(auth.bp)
    app.register_blueprint(tickets.bp)
    app.register_blueprint(sync.bp)

    with app.app_context():
        db.init_db()

    @app.get("/health")
    def health():
        db.get_db().execute("SELECT 1").fetchone()
        return jsonify(ok=True)

    @app.after_request
    def headers(resp):
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["Referrer-Policy"] = "same-origin"
        resp.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        resp.headers.setdefault("Cache-Control", "no-store")
        return resp

    @app.errorhandler(Exception)
    def on_error(exc):
        if isinstance(exc, HTTPException):
            return jsonify(error=exc.description), exc.code
        log.exception("unhandled error")
        # the front end shows "detail" in the red banner so the help desk
        # can ask the customer to read it out
        return jsonify(error="Server error", detail=f"{type(exc).__name__}: {exc}"), 500

    return app


if __name__ == "__main__":
    # bench testing only, lets the tablets in the shop reach it
    create_app().run(host="0.0.0.0", port=8080)
