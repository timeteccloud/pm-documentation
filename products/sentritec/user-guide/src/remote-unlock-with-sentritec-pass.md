---
title: Unlock a Door Remotely
portal: Sentritec Pass
section: Users and credentials
parent: use-the-sentritec-pass-app
order: 2
summary: Unlock a door from wherever you are by tapping its padlock.
hatnote: Want your phone to unlock a door as you reach it? See [Unlock a Door with Bluetooth](bluetooth-unlock-with-sentritec-pass.html).
checked: live
---

With **Remote Unlock**, you tap a door's padlock in Sentritec Pass to unlock it from wherever you are. Your keycard, PIN or face keep working at the reader as before.

## Unlock a door with Remote Unlock

Unlock a door remotely when you are not at it, for example to let a guest in. The door relocks by itself after a few seconds.

> **Important:** Prerequisites:
> - Your admin must have turned on **Remote Unlock** for you and for the door.
> - The door's reader must be online. An offline door shows **Offline** under its name, and its padlock is greyed out.
> - Your organisation may allow you to unlock a building's doors only near the building, or only on its Wi-Fi. Then Sentritec Pass must be allowed to use your phone's location, and your phone must be on the building's Wi-Fi.

1. Tap the house icon at the bottom of the screen.
   *Sentritec Pass lists the doors you have access to, by floor. Doors that are on no floor are listed under **Other**. They cannot be unlocked by phone until your admin places them on a floor.*
2. (Optional) In **Search doors…**, enter part of the door's name or floor, for example `Finance`.
3. On the door's row, tap the padlock. For a door under **Favourites**, tap its card. See [Add Favourite Doors](favourite-doors-in-sentritec-pass.html).

   ![The door list, by floor, with Main Lobby Entrance under Favourites and the padlock on its row marked](ui/remote-unlock-with-sentritec-pass/unlock-a-door-with-remote-unlock/01-door-list.webp)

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
- **Cause:** Your organisation allows you to unlock the building's doors only on the building's own Wi-Fi. The message also appears when Sentritec Pass is not allowed to use your phone's location, because it then cannot read the Wi-Fi's name.
- **Solution:** Join the building's Wi-Fi, and allow Sentritec Pass to use your phone's location, then tap the padlock again. Your phone shares the Wi-Fi's name only with location allowed.

**The Access Restricted dialog says the door device refused or cannot receive commands**
- **Cause:** The door's reader refused the unlock, or cannot take commands right now. Your access to the door is not the problem. The message is one of these:
  - **The door device refused to unlock.**
  - **The door device cannot receive commands right now.**
- **Solution:** Tap the padlock again. If the message keeps appearing, ask your admin to check the door's reader. Until then, use your keycard, PIN or face at the reader.

**The Access Restricted dialog says Remote unlock is not possible during a lockdown or a locked period.**
- **Cause:** The building is in a lockdown, or the door is locked by its schedule at this time.
- **Solution:** Use your keycard, face or PIN at the door.

**A message says the door is offline or did not respond**
- **Cause:** The door's reader lost contact with Sentritec One, or did not receive the unlock in time. The door stayed locked. The message is one of these:
  - **This door is offline.**
  - **Door did not respond.**
- **Solution:** Tap the padlock again. If the door now shows **Offline**, ask your admin to check its reader.

**A message says Failed to open, with the door's name**
- **Cause:** Sentritec One did not unlock the door, and gave no reason. The door stayed locked.
- **Solution:** Tap the padlock again. If the message appears again, ask your admin to check the door.

**A message asks me to check the door before trying again**
- **Cause:** The reader did not confirm the unlock, or the connection dropped, so the door may have opened. The message is one of these:
  - **Could not confirm the door unlocked.**
  - **Connection problem.**
- **Solution:** Check whether the door is unlocked before you tap the padlock again.

**A door I need is not in the list, or the list says No Doors**
- **Cause:** The search box still holds an earlier search, or you have no access to the door.
- **Solution:** Clear **Search doors…**, then pull the list down to refresh it. If the door is still not there, ask your admin for access.
