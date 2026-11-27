"""Check-in kiosk (ported from the original Sprint 3 kiosk): its own login, check-in with student
number AND email, walk-in sign-up, and answers that never reveal whether an account exists."""
from datetime import date

from conftest import Browser

KIOSK_EMAIL = "kiosk@torontomu.ca"
NOT_FOUND = "couldn&#39;t find a booking"


def kiosk(app):
    b = Browser(app)
    b.login(KIOSK_EMAIL, app.config["KIOSK_PASSWORD"])
    return b


def arrive(b, student_id, email):
    return b.text("/kiosk/arrive", {"student_id": student_id, "email": email}, from_page="/kiosk")


def sign_in(b, **form):
    data = dict(full_name="Alex Kim", student_id="123456789", email="alex.kim@torontomu.ca", reason="Sore throat")
    data.update(form)
    return b.text("/kiosk/walk-in", data, from_page="/kiosk")


def works_today(site, doctor_id=1):
    if not site.one("SELECT 1 FROM doctor_schedules WHERE doctor_id = ? AND weekday = ?",
                    (doctor_id, date.today().weekday())):
        site.sql("INSERT INTO doctor_schedules (doctor_id, weekday, start_time, end_time) VALUES (?, ?, '07:00', '20:00')",
                 (doctor_id, date.today().weekday()))


def test_the_tablet_has_its_own_login_and_lands_on_the_check_in_page(app):
    b = Browser(app)
    page = b.login(KIOSK_EMAIL, app.config["KIOSK_PASSWORD"])
    assert "Clinic check-in" in page
    assert "I have an appointment today" in page


def test_kiosk_page_needs_the_kiosk_login(site, app):
    assert Browser(app).get("/kiosk").status_code == 302                  # not logged in
    assert site.patient().get("/kiosk").status_code == 403                # patients can't open it
    assert site.admin().get("/kiosk").status_code == 403


def test_the_tablet_can_open_nothing_else(site, app):
    tablet = kiosk(app)
    for path in ("/walk-ins/", "/dashboard", "/appointments", "/doctor", "/emails", "/messages"):
        assert tablet.get(path).status_code in (403, 404, 302), path
    assert tablet.get("/walk-ins/").status_code == 403
    assert "Walk-ins" not in tablet.page("/kiosk")   # no staff menu on the tablet


def test_check_in_needs_both_student_number_and_email(site, app):
    patient = site.patient(1)
    appt = site.appointment(patient.user_id, 1, date.today(), "10:00")
    tablet = kiosk(app)
    assert NOT_FOUND in arrive(tablet, "500000001", "wrong@torontomu.ca")
    assert NOT_FOUND in arrive(tablet, "999999999", "patient1@torontomu.ca")
    assert site.one("SELECT status FROM appointments WHERE id = ?", (appt,))["status"] == "booked"
    page = arrive(tablet, "500000001", "Patient1@TorontoMU.ca")   # email isn't case sensitive
    assert "checked in for 10:00 with Dr. Priya Raman" in page
    assert site.one("SELECT status FROM appointments WHERE id = ?", (appt,))["status"] == "checked_in"


def test_checking_in_twice_says_already_checked_in(site, app):
    patient = site.patient(1)
    site.appointment(patient.user_id, 1, date.today(), "10:00")
    tablet = kiosk(app)
    arrive(tablet, "500000001", "patient1@torontomu.ca")
    assert "already checked in" in arrive(tablet, "500000001", "patient1@torontomu.ca")


def test_no_booking_today_gives_the_same_answer_as_no_account(site, app, monday):
    patient = site.patient(1)
    site.appointment(patient.user_id, 1, monday, "10:00")                     # not today
    site.appointment(patient.user_id, 1, date.today(), "11:00", status="cancelled")
    tablet = kiosk(app)
    assert NOT_FOUND in arrive(tablet, "500000001", "patient1@torontomu.ca")


def test_walk_in_joins_the_queue_and_shows_position(site, app):
    works_today(site)
    tablet = kiosk(app)
    assert "#1 in line" in sign_in(tablet)
    page = sign_in(tablet, full_name="Bea Lin", student_id="987654321", email="bea.lin@torontomu.ca")
    assert "#2 in line" in page and "1 person ahead" in page
    row = site.one("SELECT * FROM walk_ins WHERE patient_name = 'Bea Lin'")
    assert row["urgency"] == "normal" and row["added_by"] is None and row["student_id"] == "987654321"


def test_walk_in_form_requires_name_student_number_and_tmu_email(site, app):
    works_today(site)
    page = sign_in(kiosk(app), full_name="", student_id="12", email="a@gmail.com")
    assert "Enter your full name" in page and "9 digits" in page and "@torontomu.ca" in page
    assert site.one("SELECT 1 FROM walk_ins") is None


def test_the_same_student_cannot_join_the_queue_twice(site, app):
    works_today(site)
    tablet = kiosk(app)
    sign_in(tablet)
    assert "already in the queue" in sign_in(tablet)
    assert len(site.sql("SELECT * FROM walk_ins")) == 1


def test_walk_in_answer_is_the_same_with_or_without_an_account(site, app):
    works_today(site)
    site.patient(1)
    tablet = kiosk(app)
    with_account = sign_in(tablet, full_name="Pat One", student_id="500000001", email="patient1@torontomu.ca")
    without = sign_in(tablet, full_name="Pat Two", student_id="500000077", email="pat.two@torontomu.ca")
    assert "#1 in line" in with_account and "#2 in line" in without
    assert "account" not in with_account.lower().split("<main")[1]


def test_the_tablet_cannot_mark_a_walk_in_urgent_or_stepped_out(site, app):
    works_today(site)
    sign_in(kiosk(app), urgency="urgent", stepped_out="1")
    row = site.one("SELECT urgency, stepped_out FROM walk_ins")
    assert row["urgency"] == "normal" and row["stepped_out"] == 0


def test_walk_ins_show_closed_when_no_doctor_works_today(site, app):
    site.sql("DELETE FROM doctor_schedules WHERE weekday = ?", (date.today().weekday(),))
    assert "Walk-ins are closed for today" in kiosk(app).page("/kiosk")
