# User Admin Portal — Add Physical Location Flows

Simple flow + expectation notes for registering physical access locations.
Reflects the current portal behavior (Sites module, August 2026).

The hierarchy is **Site → Building → Floor**: a Site is the grouping label
(campus / branch), a Building is the actual structure that carries the address
and unlock policy, and Floors are where doors eventually live.

---

## 1. Add Site

**Actor:** Any admin whose role grants Sites → Add.

**Flow**

1. **Sites** module → click **Add Site** (top right)
2. Type the site name in **Site Names** — press Enter or comma to commit it
   as a chip
3. Optional bulk entry: paste a comma-separated list
   ("KL HQ, Cyberjaya, Penang Branch") — each name becomes its own chip
4. Click **Create** — one Site record is created per chip
5. The new site appears in the location tree, ready for buildings

**Expectations**

- At least **one site name** is required — an empty submit shows the
  red-border state
- A name still sitting in the input (not yet comma'd) is swept in on
  Create — a single site never needs a trailing keystroke
- Duplicate names are deduped case-insensitively as they're entered
- A Site holds **no address or geofence** — it's a grouping label; the
  physical details live on its Buildings

---

## 2. Add Building

**Actor:** Any admin whose role grants Sites → Add.

**Flow**

1. In the location tree, hover the parent site → click **+ Add building**
   (the dialog header confirms "Adding to *[site]*")
2. Fill **Building Name** (required — e.g. "Tower A")
3. Optional — **Floors**: same chip input; paste
   "Ground Floor, Level 1, Level 2" to create three floors with the building
4. Set the location — any of three ways, each keeps the others in sync:
   - **Search address** — pick a result and the full address + coordinates
     auto-fill
   - Type **Latitude / Longitude** — the address fields reverse-geocode
     from the coordinates
   - **Drag the map marker** to refine the exact position
5. Optional unlock policy:
   - **Geofence radius** (meters) — overrides the org default for this
     building's doors
   - **Wi-Fi restriction** — assign registered networks so mobile unlock
     only works on them
6. Click **Create**

**Expectations**

- Only **Building Name** is required — address, coordinates, and policy
  fields can all be added later via Edit Building
- Latitude and longitude are a **pair**: fill one and the other becomes
  required (red border); out-of-range values are rejected
- The map preview shows the marker plus the unlock-radius circle — using
  the org-default radius until a building-specific one is set
- Wi-Fi networks are picked from the **org-registered pool** (Settings) —
  the building assigns, it doesn't create
- Address is convenience data — access enforcement comes from the
  geofence / Wi-Fi settings, not the street address

---

## 3. Add Floor

**Actor:** Any admin whose role grants Sites → Add.

**Flow**

1. In the location tree, open the building → click **+ Add floor**
   (the dialog breadcrumb confirms "Adding to *[site] / [building]*")
2. Enter floor names in the chip input — comma or Enter to commit,
   paste a list for bulk entry
3. Click **Create** — one Floor record per chip

**Expectations**

- At least **one floor name** is required — red-border state on an
  empty submit
- Same chip mechanics as sites: paste-friendly, case-insensitive dedupe,
  pending input swept on Create
- Floors added at building creation and floors added here are identical —
  this flow exists for fit-outs where floor data arrives after the
  building was registered

---

## Hierarchy reference

| Level | Carries | Created via |
|---|---|---|
| Site | Name only (grouping label) | Add Site — supports bulk |
| Building | Address, coordinates, geofence radius, Wi-Fi restriction, floors | + Add building on a site |
| Floor | Name; doors attach here | With the building, or + Add floor later |
