"""TMU Clinic Booking System - Sprint 4 (final).

Run:  flask --app app run --debug
"""
import os

from flask import Flask, g, redirect, render_template, url_for

import admin
import auth
import booking
import db
import demo
import doctor_portal
import doctors
import kiosk
import reminders
import walkins


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-only-change-me"),
        DATABASE=os.path.join(app.root_path, "clinic.db"),
        ADMIN_INVITE_CODE=os.environ.get("ADMIN_INVITE_CODE", "TMU-STAFF-2026"),
        DOCTOR_INVITE_CODE=os.environ.get("DOCTOR_INVITE_CODE", "TMU-DOCTOR-2026"),
        KIOSK_PASSWORD=os.environ.get("KIOSK_PASSWORD", "kioskpass1"),   # the check-in tablet's login
        # Email notifications. With no MAIL_SERVER, emails are printed in the terminal instead.
        APP_URL=os.environ.get("APP_URL", "http://127.0.0.1:5000"),
        MAIL_SERVER=os.environ.get("MAIL_SERVER"),
        MAIL_PORT=int(os.environ.get("MAIL_PORT", "587")),
        MAIL_USERNAME=os.environ.get("MAIL_USERNAME"),
        MAIL_PASSWORD=os.environ.get("MAIL_PASSWORD"),
        MAIL_FROM=os.environ.get("MAIL_FROM", os.environ.get("MAIL_USERNAME") or "clinic@torontomu.ca"),
        MAIL_USE_TLS=os.environ.get("MAIL_USE_TLS", "1") != "0",
        AUTO_REMINDERS=True,   # check for due day-before reminders while the app is running
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if test_config:
        app.config.update(test_config)

    # Sprint 4: the defaults are public on GitHub, so warn if they're used outside development
    if not (app.debug or app.testing):
        for key, default in (("SECRET_KEY", "dev-only-change-me"), ("ADMIN_INVITE_CODE", "TMU-STAFF-2026"),
                             ("DOCTOR_INVITE_CODE", "TMU-DOCTOR-2026"),
                             ("KIOSK_PASSWORD", "kioskpass1")):
            if app.config[key] == default:
                app.logger.warning("%s is still the default value. Set the %s environment variable "
                                   "before real users sign up.", key, key)

    db.init_app(app)
    app.cli.add_command(demo.seed_demo_command)
    reminders.init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(booking.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(doctors.bp)
    app.register_blueprint(doctor_portal.bp)
    app.register_blueprint(walkins.bp)
    app.register_blueprint(kiosk.bp)
    app.jinja_env.globals["csrf_token"] = auth.csrf_token

    @app.route("/")
    def index():
        if g.user:
            return redirect(auth.home_for(g.user))
        return redirect(url_for("auth.login"))

    @app.errorhandler(403)
    def forbidden(_e):
        return render_template("error.html", title="No access",
                               message="Your account doesn't have access to that page."), 403

    @app.errorhandler(400)
    def bad_request(e):
        return render_template("error.html", title="Something went wrong", message=e.description), 400

    @app.errorhandler(404)
    def not_found(_e):
        return render_template("error.html", title="Page not found",
                               message="Check the address, or use the links above."), 404

    return app


app = create_app()
