# TMU Health Booking: demo workflow for filming

**URL:** http://127.0.0.1:5050 (port 5000 is taken by macOS AirPlay, so the app runs on 5050)

The demo starts by **creating three new accounts**: a staff (admin) account, a doctor account and a patient account. It then uses them for the rest of the video. A few ready-made demo accounts fill in the parts that need history, like a full day with a wait list or today's appointments.

Each scene **causes** something a later scene **shows**:

- The new doctor adds hours, and the new patient books with them.
- Jo cancels, and Sam is booked from the wait list automatically.
- The kiosk checks Leo in and adds a walk-in, and the doctor sees both.
- The new admin's Emails page at the end shows every email the earlier scenes sent.

Total: about 15 to 18 minutes.

---

## Cheat sheet: every login, password and code

Everything below is also written inside each scene, so you can just read top to bottom.

### Accounts you CREATE in Scene 1

| Role | Sign-up page | Full name | Email | Password | Other fields |
|---|---|---|---|---|---|
| Staff (admin) | "Register a staff account" (`/admin/register`) | `Taylor Morgan` | `taylor.morgan@torontomu.ca` | `password123` | Staff invite code: `TMU-STAFF-2026` |
| Doctor | "Register a doctor account" (`/doctor/register`) | `Dr. Nadia Hassan` | `nadia.hassan@torontomu.ca` | `password123` | Specialty `Dermatology`, Department `Primary Care`, Doctor invite code: `TMU-DOCTOR-2026` |
| Patient | "Create an account" (`/register`) | `Alex Kim` | `alex.kim@torontomu.ca` | `password123` | Student number `509876543` |

### Ready-made demo accounts (created by `seed-demo`)

| Role | Email | Password | Student # | Used in |
|---|---|---|---|---|
| Patient: Jo Park | `jo.park@torontomu.ca` | `password123` | `501111111` | Scene 4 |
| Patient: Sam Lee | `sam.lee@torontomu.ca` | `password123` | `501234567` | Scene 5 |
| Kiosk (check-in tablet) | `kiosk@torontomu.ca` | `kioskpass1` | none | Scene 6 |
| Doctor: Dr. Priya Raman | `priya.raman@torontomu.ca` | `password123` | none | Scene 7 |
| Patient: Leo Tran | `leo.tran@torontomu.ca` | `password123` | `503333333` | Typed at the kiosk |
| Admin: Front Desk | `frontdesk@torontomu.ca` | `password123` | none | Backup, if the new admin account fails |
| Doctor: Dr. Aisha Bello | `aisha.bello@torontomu.ca` | `password123` | none | Not used |
| Other patients: Maya Singh, Ava Brooks, Omar Haddad, Nia Clarke, Ben Ortiz | `first.last@torontomu.ca` | `password123` | `502222222`, `504444444`, `505555555`, `506666666`, `507777777` | Not used |

### Codes

| What | Value |
|---|---|
| Staff invite code | `TMU-STAFF-2026` |
| Doctor invite code | `TMU-DOCTOR-2026` |
| Kiosk password | `kioskpass1` |
| Password rules | At least 8 characters, typed twice. The email must end in `@torontomu.ca`. Student numbers are 9 digits. |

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
**Tip:** do one practice run, then run `seed-demo` again before the real take. It wipes the accounts you created, so you can create them again on camera.

---

## Scene 1: Create the three accounts (about 3 min)

Open **http://127.0.0.1:5050**. You land on the login page. Point out the three links under the form: **Create an account**, **Register a staff account**, **Register a doctor account**.

### 1a. Staff account: click "Register a staff account"

1. Full name `Taylor Morgan`, email `taylor.morgan@torontomu.ca`, staff invite code `WRONG-CODE`, password `password123`, confirm `password123` → submit.
   You get the error **"Staff invite code is incorrect."** Say: *"Only real clinic staff have the invite code, so nobody can make themselves an admin."*
2. Fix the code to `TMU-STAFF-2026` (and retype both passwords) → submit.
   **"Staff account created. Log in to open the dashboard."** Don't log in yet. You'll use this account in the finale.

### 1b. Doctor account: click "Register a doctor account"

1. Full name `Dr. Nadia Hassan`, email `nadia.hassan@torontomu.ca`, specialty `Dermatology`, department `Primary Care`, doctor invite code `TMU-DOCTOR-2026`, password `password123`, confirm `password123` → submit.
   **"Doctor account created. Log in and add your weekly hours so patients can book."**

### 1c. Patient account: click "Create an account"

1. First try with mistakes: full name `Alex Kim`, email `alex.kim@gmail.com`, student number `501234567`, password `password123`, confirm `password123` → submit.
   You get two errors: **"Use your @torontomu.ca email address."** and **"That student number already has an account."** Say: *"Only TMU students can sign up, and each student number gets one account. Duplicate student numbers were Sprint 4 bug fix #1."*
2. Fix them: email `alex.kim@torontomu.ca`, student number `509876543`, password `password123`, confirm `password123` → submit.
   **"Account created. Log in to book an appointment."**

---

## Scene 2: The new doctor sets up their hours (about 1 min)

Log in: `nadia.hassan@torontomu.ca` / password `password123`

1. You land on **My day**. It's empty, because this doctor has no hours yet.
2. **My hours** → **Add a shift**: **Monday**, `09:00` to `12:00` → **Add shift**.
   **"Shift added. Patients can book it now."** Say: *"Every shift becomes 30-minute slots that patients can book."*
3. **Log out.**

## Scene 3: The new patient books, reschedules and joins a wait list (about 3 min)

Log in: `alex.kim@torontomu.ca` / password `password123`

1. **Doctors**: **Dr. Nadia Hassan** is in the list now. Click her → her weekly availability grid shows Monday's slots.
2. Click **Mon Nov 30, 10:00** → **Confirm your booking** page → reason `Skin rash` → **Book appointment**.
   **"Booked with Dr. Nadia Hassan on Monday, November 30 at 10:00."**
3. On that appointment → **Reschedule** → pick **11:00** the same day.
   **"Moved to Monday, November 30 at 11:00."**
4. **Doctors** → **Dr. Marcus Chen** → **Tue Dec 1, 10:30** → reason `Annual check-up` → **Book appointment**. The admin will cancel this one in Scene 8.
5. **Book** tab → change the date to **Wed Dec 2** → **Show times**. **Dr. Daniel Okafor** is fully booked that day → **Join wait list**.
   **"You're on the wait list for Wednesday, December 02…"**
6. **My appointments**: 2 upcoming appointments, and the wait list shows Alex at **#3**.
   Mention the rules: no double booking, max 3 upcoming appointments, max 3 wait lists, and no cancelling within 2 hours of the start.
7. **Log out.**

## Scene 4: Patient Jo Park cancels, and her slot goes to the wait list (about 1 min)

Log in: `jo.park@torontomu.ca` / password `password123`

1. **My appointments** → her **Dr. Daniel Okafor** appointment on **Wed Dec 2, 13:00** → **Cancel**.
   **"Appointment cancelled."** Say: *"This slot doesn't sit empty. It goes to the first person on the wait list, Sam."* The terminal prints a "You're booked" email to Sam.
2. **Log out.**

## Scene 5: Patient Sam Lee gets the slot automatically (about 1.5 min)

Log in: `sam.lee@torontomu.ca` / password `password123`

1. The gold badge on **Messages** shows 2 new messages.
2. **Messages**: **"You're booked: Wed Dec 02 at 13:00"**, highlighted as new, with when it was emailed. Below it is older history (a reminder that's already been read).
3. **My appointments**: the new Okafor appointment is in Upcoming. Under **Past and cancelled**, today's completed visit shows the doctor's visit notes.
   Say: *"Alex moved up from #3 to #2 on that wait list."*
4. **Log out.**

## Scene 6: Check-in kiosk (front-desk tablet) (about 2 min)

Log in: `kiosk@torontomu.ca` / password `kioskpass1`. It lands on **Clinic check-in**, and that's the only page this account can open.

1. **I have an appointment today**, with the wrong email: student number `503333333`, email `wrong@torontomu.ca` → **Check in**.
   **"We couldn't find a booking for today with those details…"** Say: *"It never reveals whether an account exists. That's for privacy."*
2. Again with the right details: student number `503333333`, email `leo.tran@torontomu.ca` → **Check in**.
   **"You're checked in for 14:30 with Dr. Priya Raman."**
3. **I'm a walk-in**: full name `Zoe Patel`, student number `508888888`, email `zoe.patel@torontomu.ca`, doctor **First available**, reason `Headache` → **Join the queue**.
   **"You're #5 in line; there are 4 people ahead of you."**
4. Security check: type `127.0.0.1:5050/admin/dashboard` in the address bar → **"No access"** page.
5. Go back to `127.0.0.1:5050/kiosk` → **Log out**.

## Scene 7: Doctor Priya Raman's day (about 2.5 min)

Log in: `priya.raman@torontomu.ca` / password `password123`

(This is a ready-made doctor because she already has today's patients and walk-ins. The new doctor's day is still empty.)

1. **My day**: summary counts, and today's list with every status (Completed, No-show, Checked-in, Booked, Cancelled, from wait list).
   **Leo Tran is now Checked-in.** That came from the kiosk.
2. **Maya Singh** (checked in) → visit notes `Ankle healing well` → **Mark complete**.
3. **Leo Tran** → visit notes `Flu shot given` → **Mark complete**.
4. **No-show** only appears once an appointment's start time has passed. If **Omar Haddad's 15:30** has passed when you film, click **No-show**. Otherwise say: *"No-show unlocks after the start time, so it can't be misused."*
5. **Walk-ins** panel: **Rosa Diaz** is with you → **Done**. Then **Call next walk-in**: it calls **Elle Moreau (urgent)** before people who arrived earlier.
   Say: *"Urgent patients first, then whoever arrived earliest."*
6. **‹ Previous day / Next day ›** to show other days.
7. **Log out.**

## Scene 8: The new clinic admin, as the finale (about 4 min)

Log in: `taylor.morgan@torontomu.ca` / password `password123` (the staff account from Scene 1)

1. **Dashboard**: clinic summary tiles, **Doctors on shift** capacity bars, the **Last 7 days** trend, and today's appointment table. It already shows what the doctor just did (Maya and Leo completed).
2. **Download CSV** saves the day's appointments as a spreadsheet.
3. The reminders box → **Send now** sends tomorrow's day-before reminders. The count depends on the day you film.
4. **Next day ›** until **Tue Dec 1** → **Alex Kim's** appointment with **Dr. Marcus Chen** → **Cancel** → click **OK** in the popup.
   **"Appointment cancelled and Alex Kim notified."** Say: *"The clinic can cancel any time, and the patient gets a message and an email. Patients themselves have a 2-hour cutoff."*
5. **Walk-ins** page:
   - **Zoe Patel** (from the kiosk) is in the queue, and **Elle** is with Dr. Raman.
   - **Lucy Fox** shows **Stepped out** with a green **✓ Emailed** tag. She was emailed automatically when she moved up to #3.
   - **Add a walk-in**: name `Noah Green`, reason `Chest tightness`, urgency **Urgent**, doctor **First available** → **Add to queue**. He jumps to #1.
   - Next to **Noah**, choose **Dr. Aisha Bello** → **Send in**.
   - **Lucy Fox** → **Back in room**. **Ken Ito** → **Left**.
6. **Doctors**: every doctor with their weekly hours, including the new **Dr. Nadia Hassan** with her Monday shift. The admin can edit any doctor's hours from here.
7. **Emails**, the closing shot. Every email the system sent today, with its full text and status: Sam's wait-list booking, Alex's clinic cancellation, the walk-in "your turn is coming" emails (Dan, Lucy), and reminders.
   Say: *"With a real mail server, these go to real inboxes. In the demo they print in the terminal."*
8. **Log out.**

---

## Optional bonus clips

- **Account lockout**: on the login page, type `ben.ortiz@torontomu.ca` with a wrong password 5 times → **"locked for 15 minutes"**. Do this last.
- **Alex's cancellation message**: log in as `alex.kim@torontomu.ca` / `password123` → **Messages** shows "Your appointment was cancelled" from Scene 8.
- **Doctor linking to an existing profile**: "Register a doctor account" with email `marcus.chen@torontomu.ca`, code `TMU-DOCTOR-2026`, password `password123` (leave specialty and department empty). The account takes over Dr. Chen's existing profile, along with his schedule and bookings.

## If something looks different

- **Dates are relative to the day you run `seed-demo`.** The dates above (Mon Nov 30, Tue Dec 1, Wed Dec 2) match a demo loaded on **Fri Nov 27**. On another day, use: the **next Monday** for Dr. Hassan, any open **Dr. Chen** slot, and whichever day **Dr. Okafor** is fully booked (the one with 2 people on its wait list). Dr. Raman's hours today may also differ.
- **"An account with that email already exists"** means you already created it in a practice run. Run `flask --app app seed-demo` to reset.
- If a step fails, run `flask --app app seed-demo` again, refresh the page and start over from Scene 1.
- To stop the server, press Ctrl+C in the terminal.
