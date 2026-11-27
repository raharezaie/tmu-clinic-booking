# TMU Health Booking: demo workflow for filming

**URL:** http://127.0.0.1:5050 (port 5000 is taken by macOS AirPlay, so the app runs on 5050)

## All logins and codes (cheat sheet)

Log in at **http://127.0.0.1:5050/login**. It's the same login page for every role.

### Accounts used in this demo

| Scene | Role | Email | Password | Student # |
|---|---|---|---|---|
| 1 | Patient | `jo.park@torontomu.ca` | `password123` | `501111111` |
| 2 | Patient | `sam.lee@torontomu.ca` | `password123` | `501234567` |
| 3 | Kiosk (tablet) | `kiosk@torontomu.ca` | `kioskpass1` | none |
| 4 | Doctor (Dr. Priya Raman) | `priya.raman@torontomu.ca` | `password123` | none |
| 5 | Clinic admin (front desk) | `frontdesk@torontomu.ca` | `password123` | none |

### Other demo accounts (all use password `password123`)

| Role | Email | Student # |
|---|---|---|
| Doctor (Dr. Aisha Bello) | `aisha.bello@torontomu.ca` | none |
| Patient: Maya Singh | `maya.singh@torontomu.ca` | `502222222` |
| Patient: Leo Tran | `leo.tran@torontomu.ca` | `503333333` |
| Patient: Ava Brooks | `ava.brooks@torontomu.ca` | `504444444` |
| Patient: Omar Haddad | `omar.haddad@torontomu.ca` | `505555555` |
| Patient: Nia Clarke | `nia.clarke@torontomu.ca` | `506666666` |
| Patient: Ben Ortiz | `ben.ortiz@torontomu.ca` | `507777777` |

### What you type in the demo

| Where | Field | Value |
|---|---|---|
| Kiosk: wrong check-in (Scene 3) | Student number / Email | `503333333` / `wrong@torontomu.ca` |
| Kiosk: real check-in (Scene 3) | Student number / Email | `503333333` / `leo.tran@torontomu.ca` |
| Kiosk: walk-in (Scene 3) | Name / Student # / Email / Reason | `Alex Kim` / `509876543` / `alex.kim@torontomu.ca` / `Headache` |
| Admin: add walk-in (Scene 5) | Name / Reason / Urgency | `Noah Green` / `Chest tightness` / Urgent |
| Security check (Scene 3) | Address bar | `127.0.0.1:5050/admin/dashboard` |

### Sign-up pages and invite codes (bonus clips)

| Page | URL | Code needed |
|---|---|---|
| Patient sign-up | http://127.0.0.1:5050/register | None. Needs an `@torontomu.ca` email, a 9-digit student number, and a password of at least 8 characters typed twice (same rules for admin and doctor sign-up) |
| Admin (staff) sign-up | http://127.0.0.1:5050/admin/register | Staff invite code: `TMU-STAFF-2026` |
| Doctor sign-up | http://127.0.0.1:5050/doctor/register | Doctor invite code: `TMU-DOCTOR-2026` |

For example, a doctor can sign up as `marcus.chen@torontomu.ca` with code `TMU-DOCTOR-2026`. The account links to Dr. Marcus Chen's existing profile, along with his schedule and bookings.

These are the development defaults, and they're public on GitHub. The README says to change them before real people use the app.

The order is planned so that each scene **causes** something the next scene **shows**:
Jo cancels, so Sam gets booked from the wait list. The kiosk checks Leo in and adds a walk-in, so the doctor sees both. The admin's Emails page at the end shows every email the earlier scenes sent.

Total: about 12 to 15 minutes.

---

## Scene 0: Setup (terminal, about 1 min)

Run this right before you film, on the same day. The demo data is built around today's date.

```bash
cd ~/Downloads/tmu-clinic-sprints-2-4/sprint-4
source venv/bin/activate
pytest -q                               # say: "106 automated tests, all passing"
flask --app app seed-demo               # loads a realistic clinic day; prints the morning's emails
APP_URL=http://127.0.0.1:5050 flask --app app run --debug --port 5050
```

Keep the terminal visible in a corner. Emails print there live when they're sent.
Tip: do one practice run, then run `seed-demo` again before the real take to reset everything.

---

## Scene 1: Patient Jo Park books, reschedules, cancels (about 3 min)

Log in: `jo.park@torontomu.ca` / password `password123`

1. **Login page.** Mention there's one login page for every role, and that each role lands on its own home page.
2. **Doctors** → click **Dr. Marcus Chen** → show the weekly availability grid (30-minute slots).
3. Click an open slot (e.g. **Tue Dec 1, 10:30**) → **Confirm your booking** page → type a reason ("Annual check-up") → **Book appointment**. You get a green confirmation.
4. On that appointment → **Reschedule** → pick another time the same day (e.g. 11:30). It says "Moved to…".
5. **Book** tab: show the search by date and specialty (**Show times**). Mention the rules: no double booking, max 3 upcoming appointments, no cancelling within 2 hours of the start.
6. **My appointments** → find Jo's **Dr. Daniel Okafor** appointment (Wed Dec 2, 13:00). That day is **fully booked**, and 2 people are on its wait list.
   → **Cancel** it.
   Say: *"This slot doesn't just sit empty. Watch what happens to Sam."* (The terminal prints a "You're booked" email to Sam.)
7. **Log out.**

## Scene 2: Patient Sam Lee gets the slot automatically (about 1.5 min)

Log in: `sam.lee@torontomu.ca` / password `password123`

1. Point out the gold badge on **Messages**: 2 new.
2. **Messages**: "You're booked: Wed Dec 02 at 13:00", highlighted as new, with when it was emailed. Below it is older history (a reminder that's already been read).
3. **My appointments**: the new Okafor appointment is in Upcoming. He's no longer on that wait list.
   Scroll to **Past and cancelled**: today's completed visit shows the doctor's visit notes.
4. **Log out.**

## Scene 3: Check-in kiosk (front desk tablet) (about 2 min)

Log in: `kiosk@torontomu.ca` / password `kioskpass1`. It lands on **Clinic check-in**, and that's the only page it can open.

1. **I have an appointment today** with wrong details: student number `503333333`, email `wrong@torontomu.ca` → **Check in**.
   Generic answer: "We couldn't find a booking…". Say: *"It never reveals whether an account exists. That's a privacy feature."*
2. Again with the right details: `503333333` / `leo.tran@torontomu.ca` → "You're checked in for 14:30 with Dr. Priya Raman."
3. **I'm a walk-in**: Name `Alex Kim`, student number `509876543`, email `alex.kim@torontomu.ca`, doctor **First available**, reason "Headache" → **Join the queue**.
   It says "You're #5 in line; there are 4 people ahead of you."
4. Security moment: type `127.0.0.1:5050/admin/dashboard` in the address bar → **"No access"** page.
5. Go back to the check-in page and **Log out**.

## Scene 4: Doctor Priya Raman's day (about 3 min)

Log in: `priya.raman@torontomu.ca` / password `password123`

1. **My day**: summary counts, and today's list with every status (Completed, No-show, Checked-in, Booked, Cancelled, "from wait list").
   Point out that **Leo Tran is now Checked-in**. That came from the kiosk.
2. **Maya Singh** (checked in) → type visit notes ("Ankle healing well") → **Mark complete**.
3. **Leo Tran** → notes ("Flu shot given") → **Mark complete**.
4. **No-show**: this button only appears once an appointment's start time has passed. If **Omar Haddad's** 15:30 slot is in the past when you film, click **No-show**; otherwise say *"No-show unlocks after the start time, so it can't be misused."*
5. **Walk-ins** panel: **Rosa Diaz** is with you → **Done**.
   Then **Call next walk-in**. It calls **Elle Moreau (urgent)**, even though others arrived earlier. Say: *"Urgent patients go first, then whoever arrived earliest."*
6. **‹ Previous day / Next day ›** to show other days.
7. **My hours** → **Add a shift** (e.g. Saturday 10:00–12:00) → **Add shift**. Say: *"If a full day has a wait list, new hours go to those patients first."* (This was Sprint 4 bug fix #3.)
8. **Log out.**

## Scene 5: Clinic admin / front desk (about 4 min, the finale)

Log in: `frontdesk@torontomu.ca` / password `password123`

1. **Dashboard**: Clinic summary tiles, **Doctors on shift** capacity bars, **Last 7 days** trend, and today's appointment table. Everything the doctor just did is reflected here (Maya and Leo completed).
2. **Download CSV**: the day's appointments as a spreadsheet.
3. Reminders box: **Send now** sends tomorrow's day-before reminders (the count depends on the day you film).
4. **Next day ›** until **Tue Dec 1** → Jo's **Dr. Chen** appointment → **Cancel** (click OK in the popup).
   "Appointment cancelled and Jo Park notified." Say: *"The clinic can cancel any time. Patients have a 2-hour cutoff."*
5. **Walk-ins** page:
   - The queue shows **Alex Kim** (from the kiosk) and **Elle** (with Dr. Raman).
   - **Lucy Fox** shows **Stepped out** with a green **✓ Emailed** tag. She was emailed automatically when she moved up to #3.
   - **Add a walk-in**: `Noah Green`, reason "Chest tightness", **Urgent**, First available → **Add to queue**. He jumps to #1.
   - Noah → choose **Dr. Aisha Bello** → **Send in**.
   - **Lucy Fox** → **Back in room**.
   - **Ken Ito** → **Left**.
6. **Doctors**: every doctor with their weekly hours and upcoming bookings; you can edit any doctor's hours from here.
7. **Emails**, the closing shot. Every email the system sent today, with its full text and status:
   wait-list booking (Sam), clinic cancellation (Jo), walk-in "your turn is coming" (Dan, Lucy), reminders.
   Say: *"With a real mail server set, these go to inboxes. In the demo they print in the terminal."*
8. **Log out.**

---

## Optional bonus clips (if you have time)

- **Registration rules**: **Create account** → try `alex@gmail.com` (only @torontomu.ca is allowed), or student number `501234567` (already taken: Sprint 4 bug fix #1).
- **Account lockout**: enter a wrong password 5 times for `ben.ortiz@torontomu.ca` → "locked for 15 minutes". Do this last, since that account stays locked for 15 minutes.
- **Wait list position**: before Scene 1, log in as Sam and show **Wait lists you're on** (#1 for Dr. Okafor's full day). Then Scene 2 shows him booked off it.

## If something looks different

- **Dates and times are relative to the day you run `seed-demo`.** Names and roles stay the same, but the full Okafor day, the Chen slots and Dr. Raman's hours can move. Today (Fri Nov 27) Dr. Raman works 13:00–16:00.
- If a step fails, stop, run `flask --app app seed-demo` again, refresh, and restart from Scene 1.
- To stop the server: Ctrl+C in the terminal.
