"""Clinic check-in tablet: walk-ins join the queue, booked patients mark themselves arrived.

Ported from the original kiosk (Markiian's Sprint 3 commit 270dd9e). The tablet logs in with its
own kiosk account and can open nothing else. Its answers never say whether an account exists
for the details someone typed.
"""
from datetime import date

from flask import Blueprint, flash, redirect, render_template, request, url_for
from werkzeug.datastructures import MultiDict

import appointments
import walkins
from appointments import BookingError
from auth import STUDENT_ID, TMU_EMAIL, login_required
from db import get_db

bp = Blueprint("kiosk", __name__, url_prefix="/kiosk")

NOT_FOUND = "We couldn't find a booking for today with those details. Please see the front desk."


@bp.route("")
@login_required(role="kiosk")
def home():
    return render_template("kiosk.html", doctors=walkins.doctors_working_today())


@bp.route("/walk-in", methods=("POST",))
@login_required(role="kiosk")
def walk_in():
    f = request.form
    name = f.get("full_name", "").strip()[:80]
    student_id = f.get("student_id", "").strip()
    email = f.get("email", "").strip().lower()
    errors = []
    if not name:
        errors.append("Enter your full name.")
    if not STUDENT_ID.match(student_id):
        errors.append("Student number must be 9 digits.")
    if not TMU_EMAIL.match(email):
        errors.append("Use your @torontomu.ca email address.")
    if errors:
        flash(" ".join(errors), "error")
        return redirect(url_for("kiosk.home"))

    if get_db().execute(
        "SELECT 1 FROM walk_ins WHERE student_id = ? AND status = 'waiting' AND substr(arrived_at, 1, 10) = ?",
        (student_id, date.today().isoformat()),
    ).fetchone():
        flash("You're already in the queue. Please see the front desk if you need to change anything.", "error")
        return redirect(url_for("kiosk.home"))

    # Only these fields are accepted, so the tablet can't mark anyone urgent or stepped out
    form = MultiDict([
        ("patient_name", name), ("student_id", student_id), ("email", email),
        ("reason", f.get("reason", "").strip() or "Walk-in (no reason given)"),
        ("preferred_doctor_id", f.get("preferred_doctor_id", "")),
    ])
    try:
        entry_id = walkins.add(form, added_by=None)
    except walkins.WalkInError as e:
        flash(str(e), "error")
        return redirect(url_for("kiosk.home"))

    position = next(q["position"] for q in walkins.todays_queue()["waiting"] if q["id"] == entry_id)
    ahead = position - 1
    when = ("you're next" if ahead == 0 else
            f"there {'is' if ahead == 1 else 'are'} {ahead} {'person' if ahead == 1 else 'people'} ahead of you")
    flash(f"You're #{position} in line; {when}. Please take a seat.", "success")
    return redirect(url_for("kiosk.home"))


@bp.route("/arrive", methods=("POST",))
@login_required(role="kiosk")
def arrive():
    email = request.form.get("email", "").strip().lower()
    student_id = request.form.get("student_id", "").strip()
    appt = get_db().execute(
        """SELECT a.*, d.full_name AS doctor_name FROM appointments a
           JOIN users u ON u.id = a.patient_id JOIN doctors d ON d.id = a.doctor_id
           WHERE u.role = 'patient' AND u.email = ? AND u.student_id = ?
             AND a.appt_date = ? AND a.status IN ('booked', 'checked_in')
           ORDER BY a.status = 'checked_in', a.start_time LIMIT 1""",
        (email, student_id, date.today().isoformat()),
    ).fetchone() if email and student_id else None
    if appt is None:
        flash(NOT_FOUND, "error")
    elif appt["status"] == "checked_in":
        flash(f"You're already checked in for {appt['start_time']} with {appt['doctor_name']}.", "info")
    else:
        try:
            appointments.check_in(appt)
            flash(f"You're checked in for {appt['start_time']} with {appt['doctor_name']}. Please take a seat.",
                  "success")
        except BookingError:
            flash(NOT_FOUND, "error")
    return redirect(url_for("kiosk.home"))
