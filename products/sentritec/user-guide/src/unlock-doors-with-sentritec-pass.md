---
title: Unlock doors with Sentritec Pass
portal: Sentritec Pass
section: Users and credentials
parent: use-the-sentritec-pass-app
order: 2
summary: Open a door from your phone with Remote Unlock or Bluetooth Unlock, and keep the doors you use most at the top.
checked: live
---

There are two ways to unlock a door with Sentritec Pass:

- [Remote Unlock](#unlock-a-door-with-remote-unlock)
- [Bluetooth Unlock](#unlock-a-door-with-bluetooth-unlock)

Your keycard, PIN or face keep working at the reader as before.

## Unlock a door with Remote Unlock

With **Remote Unlock**, you tap a door's padlock to unlock it from wherever you are, for example to let a visitor in. The door relocks by itself after a few seconds.

> **Important:** Prerequisites:
> - Your admin must have turned on **Remote Unlock** for you and for the door.
> - The door's reader must be online. An offline door shows **Offline** under its name, and its padlock is greyed out.
> - Your organisation may allow you to unlock a building's doors only near the building, or only on its Wi-Fi. Then Sentritec Pass must be allowed to use your phone's location, and your phone must be on the building's Wi-Fi.

1. Tap the house icon at the bottom of the screen.
   *Sentritec Pass lists the doors you have access to, by floor. Doors that are on no floor are listed under **Other**.*
2. (Optional) In **Search doors…**, enter part of the door's name or floor, for example `Finance`.
3. On the door's row, tap the padlock. For a door under **Favourites**, tap its card.

   ![The door list, by floor, with Main Lobby Entrance under Favourites and the padlock on its row marked](ui/unlock-doors-with-sentritec-pass/unlock-a-door-with-remote-unlock/01-door-list.webp)

   *The door shows **Unlocking…**, and **Still trying…** after 3 seconds. When the door unlocks, the padlock turns green and opens. While it is green, tapping it again does nothing.*

### Troubleshooting

**The Access Restricted dialog appears**
- **Cause:** Sentritec One refused the unlock. The dialog gives the reason, for example:
  - **Remote unlock is not enabled for this door.**
  - **You do not have access to this door.**
  - **Your door access is not active.**
- **Solution:** Ask your admin to check your access to the door. Until then, use your keycard, PIN or face at the reader.

**The Access Restricted dialog says how near the building I must be, or asks for location**
- **Cause:** Your organisation allows you to unlock the building's doors only near the building. The message is one of these:
  - **You must be within 50 m of the building to unlock doors.** The number is the distance allowed.
  - **Location access is required to unlock doors.**
- **Solution:** Move closer to the building. If the message asks for location, turn on your phone's location and allow Sentritec Pass to use it, then tap the padlock again.

**The Access Restricted dialog says You are not on an authorized WiFi network.**
- **Cause:** Your organisation allows you to unlock the building's doors only on the building's own Wi-Fi.
- **Solution:** Join the building's Wi-Fi, then tap the padlock again.

**The Access Restricted dialog says Remote unlock is not possible during a lockdown or a locked period.**
- **Cause:** The building is in a lockdown, or the door is locked by its schedule at this time.
- **Solution:** Use your keycard, face or PIN at the door.

**A message says the door is offline or did not respond**
- **Cause:** The door's reader lost contact with Sentritec One, or did not receive the unlock in time. The door stayed locked. The message is one of these:
  - **This door is offline.**
  - **Door did not respond.**
- **Solution:** Tap the padlock again. If the door now shows **Offline**, ask your admin to check its reader.

**A message asks me to check the door before trying again**
- **Cause:** The reader did not confirm the unlock, or the connection dropped, so the door may have opened. The message is one of these:
  - **Could not confirm the door unlocked.**
  - **Connection problem.**
- **Solution:** Check whether the door is unlocked before you tap the padlock again.

**A door I need is not in the list, or the list says No Doors**
- **Cause:** The search box still holds an earlier search, or you have no access to the door.
- **Solution:** Clear **Search doors…**, then pull the list down to refresh it. If the door is still not there, ask your admin for access.

## Unlock a door with Bluetooth Unlock

With **Bluetooth Unlock**, your phone unlocks a door when you reach its reader, without tapping anything. Each door's reader is set to be triggered in its own way. Bluetooth also works at a door that shows **Offline**.

> **Important:** Prerequisites:
> - Your admin must have turned on **Bluetooth Unlock** for you and for the door.
> - Your phone's Bluetooth must be on, and Sentritec Pass must be allowed to use it.
> - **Bluetooth Access** must be on in Sentritec Pass. It starts on. See [Turn Bluetooth unlock off on your phone](#turn-bluetooth-unlock-off-on-your-phone).

1. Tap the house icon at the bottom of the screen.
2. On the door's row, tap the information icon (i), at the start of the row.
   *A dialog shows how to trigger this door's reader:*
   - **Bring phone to reader**: hold your phone a few inches from the reader. On an iPhone, holding it too close may open Apple Wallet.
   - **Approach and wave**: walk up to the reader and wave your hand near it.
   - **Approach**: walk to within a couple of feet of the reader.
3. At the door, do what the dialog shows.
   *Sentritec Pass shows no message when the door unlocks.*

### Troubleshooting

**A bar at the top of the door list says Bluetooth permission needed**
- **Cause:** Sentritec Pass is not allowed to use Bluetooth.
- **Solution:** On Android, tap the bar, then allow Sentritec Pass to use Bluetooth. On an iPhone, go to **Settings › Sentritec › Bluetooth** on your phone and turn it on.

**A bar at the top of the door list says Bluetooth is off**
- **Cause:** Your phone's Bluetooth is turned off.
- **Solution:** On Android, tap the bar, then turn on Bluetooth. On an iPhone, turn on Bluetooth from Control Centre.

**A bar at the top of the door list says Bluetooth unlock not set up**
- **Cause:** Your account has no Bluetooth unlock yet.
- **Solution:** Ask your admin to turn on **Bluetooth Unlock** for you.

**A bar at the top of the door list says Bluetooth unlock unavailable**
- **Cause:** Sentritec Pass could not start Bluetooth unlock.
- **Solution:** Tap the bar to try again. If **Still unavailable** appears, try again later.

## Turn Bluetooth unlock off on your phone

Turn off **Bluetooth Access** when you do not want your phone to unlock doors as you pass them. You can still unlock doors with the padlock. Turn it back on the same way.

1. Tap the grid icon at the bottom right of the screen.
2. Under **Configuration**, turn off **Bluetooth Access**.

### Troubleshooting

**Bluetooth Access turns itself off again when I turn it on**
- **Cause:** Sentritec Pass is not allowed to use Bluetooth, or your phone's Bluetooth is off. A message says which:
  - **Bluetooth permission is required to turn on Bluetooth access.**
  - **Please turn on Bluetooth to use Bluetooth access.** <!-- guide-style: ok -->
- **Solution:** Allow Sentritec Pass to use Bluetooth, or turn on your phone's Bluetooth, then turn on **Bluetooth Access** again.

## Keep your favourite doors at the top

Add the doors you use most to your favourites. They appear as cards under **Favourites**, at the top of the door list. Your favourites are saved on this phone only.

1. Tap the house icon at the bottom of the screen.
2. Tap the star, at the right of **Search doors…**.
   *A star appears at the end of each door's row.*
3. Tap the star of each door to add. To take a door out of your favourites, tap its star again.
4. Tap **Done**.
