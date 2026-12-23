---
title: Unlock a Door with Bluetooth
portal: Sentritec Pass
section: Access control
order: 2
summary: Unlock a door by reaching its reader with your phone, and turn Bluetooth Unlock off when you do not want it.
hatnote: Want to unlock a door from wherever you are? See [Unlock a Door Remotely](remote-unlock-with-sentritec-pass.html).
checked: live
---

With **Bluetooth Unlock**, your phone unlocks a door when you reach its reader, without tapping anything. A keycard, PIN or face still works at the reader as before.

## Unlock a door with Bluetooth Unlock

Use Bluetooth Unlock when you are at the door. Each door's reader is set to be triggered in its own way, and Bluetooth also works at a door that shows **Offline**.

> **Important:** Prerequisites:
> - Your admin must have turned on **Bluetooth Unlock** for you and for the door.
> - Your phone's Bluetooth must be on, and Sentritec Pass must be allowed to use it.
> - **Bluetooth Access** must be on in Sentritec Pass. It starts on. See [Turn Bluetooth unlock off on your phone](#turn-bluetooth-unlock-off-on-your-phone).

1. Tap the house icon at the bottom of the screen.
2. On the door's row, tap the information icon (i), at the start of the row.

   ![The dialog for a door set to Bring phone to reader, with a picture of a phone held near the reader](ui/bluetooth-unlock-with-sentritec-pass/unlock-a-door-with-bluetooth-unlock/02-how-to-trigger-the-reader.webp)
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

**Nothing happens when I reach the reader**
- **Cause:** **Bluetooth Unlock** is off for the door, its site or your organisation, or the door is not in your access level.
- **Solution:** Ask your admin to check the door's **Access Methods** and your access.

## Turn Bluetooth unlock off on your phone

Turn off **Bluetooth Access** to stop your phone unlocking doors as you pass them. The padlock still unlocks doors. Turn it back on the same way.

1. Tap the grid icon at the bottom right of the screen.
2. Under **Configuration**, turn off **Bluetooth Access**.

### Troubleshooting

**Bluetooth Access turns itself off again when I turn it on**
- **Cause:** Sentritec Pass is not allowed to use Bluetooth, or your phone's Bluetooth is off. A message says which:
  - **Bluetooth permission is required to turn on Bluetooth access.**
  - **Please turn on Bluetooth to use Bluetooth access.** <!-- guide-style: ok -->
- **Solution:** Allow Sentritec Pass to use Bluetooth, or turn on your phone's Bluetooth, then turn on **Bluetooth Access** again.
