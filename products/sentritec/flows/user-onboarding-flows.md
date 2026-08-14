# User Admin Portal — User Onboarding Flows

Simple flow + expectation notes for the three ways people enter the system.
Reflects the current portal behavior (Users module, August 2026).

---

## 1. Add User (manual)

**Actor:** Any admin whose role grants Users → Add.

**Flow**

1. Users → **User** tab → click **Add User**
2. Fill **First Name**, **Last Name**, **Email** (required)
3. **Role** defaults to *Access User* — leave as-is for a door-access person
   - Picking *Admin* instead reveals the **Admin Role** select (and a required
     **Sites** picker when the role is site-scoped, e.g. Site Admin)
4. Pick **User Groups** — this is what grants doors (groups → access levels)
5. Optional: tick **Set validity period** for contractors/interns (end date required)
6. Click **Create**

**Expectations**

- Required-field misses show a **red border only** — no helper text (system convention)
- New user lands at the top of the User tab with status **Active**
- **No invitation is sent automatically** — App Access reads *Not invited* until the
  admin clicks the send-invitation action (then *Invited*, then *In use* once the app is set up)
- A user with no groups shows Status **Inactive** (nothing grants a door yet) — expected, not an error
- No credentials exist yet; enrollment (card / PIN / face / app) happens afterwards, per user or in bulk

---

## 2. Add Group

**Actor:** Any admin whose role grants User Groups → Add.

**Flow**

1. Users → **Group** tab → click **New Group**
2. Name the group
3. Bind one or more **Access Levels** — the group *is* the access policy
4. Optional: set a group **validity window** (e.g. a project team that expires)
5. Create, then use **Edit members** to assign people (or assign from the User tab's bulk action)

**Expectations**

- A group with **no access levels grants nothing** — it can exist purely for organisation;
  the Access Levels column shows "—"
- All door access flows **through access levels** — there is no per-door allow-list on a group
- Validity states surface in the table: active, **scheduled** (future start), **expired**
- Member count updates live; a member's own validity window AND-composes with the group's

---

## 3. Add with SSO / SCIM (provisioned)

**Actor:** Full Access Admin (Settings → SSO / SCIM are admin-management-grade permissions).
People then arrive automatically from the identity provider.

**Flow**

1. Settings → **SSO**: connect the IdP (Google / Microsoft) so provisioned users can sign in
2. Settings → **SCIM provisioning**: enable and exchange the token with the IdP
3. IdP pushes users → they appear on the User tab with the **SCIM** source label
4. Users → Group tab → **Add SCIM Group**: tick directory groups to pull in;
   apply an access-level policy to the imported groups
5. Ongoing syncs keep names, emails, and memberships aligned with the directory

**Expectations**

- SCIM users' **identity fields are IdP-owned** — name/email/groups are locked in
  Edit Details; changes made here would be overwritten on the next sync
- **Role and account status stay SentriTec-owned** — a SCIM user can still be
  promoted to admin or deactivated locally
- Freshly imported SCIM groups arrive with **no access levels** — access is granted
  deliberately in SentriTec, never inferred from the directory
- Deprovisioning in the IdP removes the user's access on the next sync
- Credentials are never provisioned by SCIM — enrollment stays a portal/app action

---

## Which path when?

| Situation | Path |
|---|---|
| One-off hire, contractor, visitor's host | Add User |
| A team sharing the same doors | Add Group, then assign members |
| Company on Google/Microsoft directory | SSO + SCIM — users and groups arrive on their own |
