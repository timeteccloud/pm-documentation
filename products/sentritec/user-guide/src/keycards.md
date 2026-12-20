---
title: Add and Manage Keycards
portal: User Admin Portal
section: Users and credentials
parent: give-users-credentials
order: 2
summary: Give a user a card to hold to a door's reader, and stop or remove it when it is lost or no longer needed.
permission: Users
checked: live
---

A keycard is a card that a person holds to a door's reader. A person can hold up to 4 active keycards.

## Add a keycard

Add a keycard when a person gets a new card, or replaces a lost one. The card opens only the doors their user groups give them access to.

> **Important:** Prerequisites:
> - The person must already be a user. See [Add a user](add-users.html#add-a-user).

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the **Keycard** row, click the **Add new card** icon (+).
   *The Add new keycard dialog opens.*
3. In **Card UID**, enter the UID printed on the card.
4. Click **Create**.

### Troubleshooting

**The message This card ID is already assigned to another user in this tenant appears**
- **Cause:** Another user already holds a keycard with this UID.
- **Solution:** Check the UID printed on the card. If the card now belongs to this person, remove it from the other user first. See [Remove a keycard](#remove-a-keycard).

**The Add new card icon is greyed out**
- **Cause:** The tip on the icon gives the reason:
  - **Maximum 4 cards reached**: the person already holds 4 active keycards.
  - **You do not have permission to change Access credential (PIN, Keycard, Face).**: your admin role cannot change credentials.
- **Solution:**
  - For the limit, [deactivate](#deactivate-a-keycard) or [remove](#remove-a-keycard) a keycard the person no longer uses, then add the new one.
  - For the permission, ask your Full Access Admin to add the keycard, or to change your role.

**The Add new card icon does not appear**
- **Cause:** Your admin role does not include **Edit** on **Manage Credentials**, under **Users**.
- **Solution:** Ask your Full Access Admin to add the keycard, or to change your role.

## Deactivate a keycard

Deactivate a keycard when it is lost, or when the person must stop using it for a while. The card stays on the person's list, and you can reactivate it later.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the card's tile under **Keycard**, click the **More actions** icon (the three dots).
3. Click **Deactivate**, then click **Deactivate** again in the dialog.
   *The card's status changes to Deactivated. It no longer opens any door.*

## Reactivate a keycard

Reactivate a keycard when a deactivated card turns up again, or the person needs it back.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the card's tile under **Keycard**, click the **More actions** icon (the three dots).
3. Click **Reactivate**, then click **Reactivate** again in the dialog.
   *The card's status changes to Active. It opens the doors the person has access to again.*

### Troubleshooting

**The card stays Deactivated, and a message appears**
- **Cause:** The message gives the reason:
  - **Maximum 4 RFID cards allowed per user**: the person already holds 4 active keycards.
  - **This card number is already assigned to a user in this building**: the card's UID is now on another user's active keycard.
- **Solution:**
  - For the limit, [deactivate](#deactivate-a-keycard) or [remove](#remove-a-keycard) a keycard the person no longer uses, then reactivate this one.
  - For the UID, find out who holds the card now. Remove it from the user who no longer uses it. See [Remove a keycard](#remove-a-keycard).

## Remove a keycard

Remove a keycard when the card will never be used again, or when it now belongs to someone else.

1. Go to **Users › User**, then click the person's name.
   *The person's details page opens on the **Credentials** tab.*
2. On the card's tile under **Keycard**, click the **More actions** icon (the three dots).

   > **Warning:** **Remove** deletes the keycard for good. To stop a lost card for now, [deactivate](#deactivate-a-keycard) it instead.

3. Click **Remove**, then click **Remove** again in the dialog.
