# User Admin Portal — Temporary Key Flows

Simple flow + expectation notes for issuing and revoking visitor keys.
Reflects the current portal behavior (Temporary Keys module, August 2026).

---

## 1. Add Temporary Key

**Actor:** Any admin whose role grants Temporary Keys → Add (Site Admins issue
only against their own site's access levels).

**Flow**

1. Access Control → **Temporary Keys** → click **Add Temp Key**
2. Left side — fill the guest form:
   - **Guest Name** (required)
   - **Purpose** (optional — "Client meeting", "Delivery", "Family visit")
   - **Email** (optional — where the pass will be sent)
   - **Valid From / Valid To** (required; defaults to a ~1-day window starting shortly)
3. Right side — **Assign Access Level** panel: search and tick at least one level
   (expand a row to preview exactly which doors it grants)
4. Click **Create**
5. Open the key's **pass** (QR icon on the row): QR code + 6-digit PIN, validity,
   access levels, host, purpose
6. Click **Share** — opens the admin's email app with a pre-drafted pass email
   (recipient pre-filled when the key has an email)

**Expectations**

- Guest name, a valid time window, and **at least one access level** are required —
  misses show the red-border state; the level panel header reads *None assigned yet* in red
- Status derives live from the window: **Upcoming** (before start) → **Active** →
  **Expired** (after end) — no manual status management
- The email is optional by design: with none set, the admin hands the pass over
  another channel (front desk, WhatsApp) via Share's draft
- QR and PIN are two paths to the **same key** — same window, same doors, revoked together
- Temp keys work on **QR-capable readers only** (Access Core Pro / Face Core);
  card-only doors can't accept them
- Issuing never touches the user list — a guest is not a User record

---

## 2. Revoke Temporary Key

**Actor:** Any admin whose role grants Temporary Keys → Delete (revoke).

**Flow**

1. Access Control → **Temporary Keys**
2. Single key: click the **revoke** action on the row → confirm in the dialog
3. Bulk: tick multiple rows → **Revoke** in the bulk-action bar → one confirm for the set
4. Row flips to the red **Revoked** badge

**Expectations**

- Revocation is **immediate** — QR and PIN both stop working at the reader,
  even if the validity window is still open
- Revoked keys are **kept in the list** (not deleted) so the record is auditable;
  filter Status → Revoked to review them
- Revocation is **final** — there is no un-revoke; issue a fresh key if the guest
  still needs access (new QR + new PIN, old artifacts stay dead)
- Expired keys don't need revoking — the window already closed them; revoke exists
  for cutting access **early**
- The revocation (who, when, which key) lands in the audit trail

---

## Status reference

| Badge | Meaning |
|---|---|
| Active (green) | Window is open right now — QR/PIN work |
| Upcoming (amber) | Issued, window hasn't started yet |
| Expired (grey) | Window closed on its own |
| Revoked (red) | An admin cut it off early — permanent |
