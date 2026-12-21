---
title: Send Alerts to Slack or Teams
portal: User Admin Portal
section: Integrations
order: 2
summary: Send device alerts, such as a device going offline, to a Slack or Microsoft Teams channel, and check that each alert arrived.
permission: Alert Integration
beta: yes
---

The Alert Integration page sends security and device-health events to your Slack or Microsoft Teams channels. It has three parts:

- **Destinations** lists the channels Sentritec One sends alerts to.
- **Alert rules** decides which events go to which channel.
- **Recent deliveries** shows each alert sent and whether it arrived.

> **Note:** **Alert Integration** is marked **Beta**. It is in the side menu only for organisations that have the feature.

## Destinations

### Connect a channel

Connect a channel for each Slack or Microsoft Teams channel that receives alerts, such as your security team's channel. The channel receives nothing until an alert rule sends to it.

> **Important:** Prerequisites:
> - The channel must have a webhook URL. For Slack, create an incoming webhook for the channel. For Microsoft Teams, create a Workflow webhook for the channel.

1. Go to **Alert Integration**, then click the **Connect destination** icon (the gear), at the right end of the page's title bar.
   *The Connect a channel panel opens.*
2. In the **Connect a channel** panel:
   1. In **Provider**, select **Slack incoming webhook** or **Microsoft Teams Workflow webhook**. You cannot change it later.
   2. In **Display name**, enter the name the channel goes by in Sentritec One, for example `Security Operations`.
   3. (Optional) In **Channel name**, enter the channel's name, for example `#security-alerts`.
   4. In **Webhook URL**, paste the channel's webhook URL. Sentritec One never shows it again.
3. Click **Connect**.
   *The channel appears under **Destinations** with the status **ACTIVE**.*

**Next:** check that the channel receives alerts. See [Send a test alert](#send-a-test-alert).

#### Troubleshooting

**I click Connect and the panel stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why:
  - **Display name is required.**
  - **Webhook URL is required.** or **Enter a valid webhook URL.**
  - **Webhook URL must use HTTPS.**
  - **Slack webhooks must use hooks.slack.com.**
  - **Enter a valid Microsoft Teams Workflow webhook URL.**
- **Solution:**
  1. Check that **Provider** matches the webhook, and copy the webhook URL again.
  2. Click **Connect** again.

### Send a test alert

Send a test alert after you connect a channel or change its webhook, to check that the alert reaches the channel. The test goes to that channel only, whatever the alert rules say.

1. Go to **Alert Integration**, then on the channel's card under **Destinations**, click **Send test**.
   *The channel receives a **Test notification** message. The test also appears under **Recent deliveries**.*

#### Troubleshooting

**The message Test delivery failed appears**
- **Cause:** Slack or Microsoft Teams refused the webhook, or could not be reached. The channel's status changes to **ERROR**, and no rule sends alerts to it until a test succeeds. To see the status and the reason on the card, click the **Refresh** icon beside **Recent deliveries**.
- **Solution:**
  1. Create a new webhook for the channel, then paste it into the channel. See [Edit a channel](#edit-a-channel).
  2. Click **Send test** again.
     *The card shows **ACTIVE** again.*

### Edit a channel

Edit a channel when its name changes, or when its webhook URL is replaced. To move a channel from Slack to Microsoft Teams, disconnect it and connect a new one.

1. Go to **Alert Integration**, then on the channel's card under **Destinations**, click the **Edit destination** icon (the pencil).
   *The Edit channel panel opens. **Provider** is greyed out.*
2. Change the channel's **Display name** or **Channel name**.
3. (Optional) In **Webhook URL**, paste the new webhook URL. Leave it blank to keep the current one.
4. Click **Save changes**.

### Disconnect a channel

Disconnect a channel when your organisation stops using it, or before you move it to another provider.

> **Warning:** Disconnecting a channel cannot be undone. Its alert rules are deleted too, and its alerts leave **Recent deliveries**. To send alerts there again, connect the channel and create its rules again.

1. Go to **Alert Integration**, then on the channel's card under **Destinations**, click the **Disconnect destination** icon (the bin).
2. In the dialog, click **Disconnect**.

## Alert rules

### Create an alert rule

Create a rule to decide which events go to a channel. Each rule sends to one channel, and starts turned on.

> **Important:** Prerequisites:
> - At least one channel must be connected. Until then, **Add Rule** does not appear. See [Connect a channel](#connect-a-channel).

1. Go to **Alert Integration**, then click **Add Rule**.
   *The Create alert rule dialog opens. **Device offline** and **Device recovered** are checked.*
2. In the **Create alert rule** dialog:
   1. In **Rule name**, enter a name that says what the rule is for, for example `Security incidents`.
   2. In **Destination**, select the channel. The first channel is selected.
   3. In **Minimum severity**, select **Info and above**, **Warning and above** or **Critical only**. The rule sends only the events at that severity or higher.
   4. Under **Event types**, check each event the rule sends, and uncheck the others.
3. Click **Create rule**.

The events, and the severity each is sent at:

| Event type | Severity | When it is sent |
| --- | --- | --- |
| **Device offline** | Critical | A device stops responding |
| **Device recovered** | Info | A device that was offline responds again |
| **Device tamper** | Critical | A device reports that it was tampered with |

**Device recovered** is sent only by a rule set to **Info and above**. **Door forced open**, **Door held open** and **Door restored** are greyed out and marked **Needs a door sensor**. Point at one to see why. A device sends **Device tamper** only when its **Tamper Alarm** is turned on in **Hardware Settings**.

**Next:** check that the rule sends to its channel. See [Queue a test event](#queue-a-test-event).

#### Troubleshooting

**I click Create rule and the dialog stays open**
- **Cause:** A field outlined in red is empty or not valid. The message under it says why:
  - **Rule name is required.**
  - **Destination is required.**
  - **Minimum severity is required.**
  - **Select at least one event type.**
- **Solution:**
  1. Correct each field outlined in red.
  2. Click **Create rule** again.

**Add Rule does not appear**
- **Cause:** No channel is connected yet, or your admin role includes **View** but not **Edit** on **Alert Integration**. Without **Edit**, the page also hides the gear icon and every edit and delete icon.
- **Solution:** Connect a channel first. See [Connect a channel](#connect-a-channel). For the role, ask your Full Access Admin to change it.

### Queue a test event

Queue a test event to check that your rules send alerts to their channels. Sentritec One raises a test **Device offline** event at Critical severity. Each turned-on rule with **Device offline** checked sends it to its channel.

1. Go to **Alert Integration**, then under **Alert rules**, click **Queue test event**.
   *After a moment, a **Test security event** row appears under **Recent deliveries** for each rule that sent it.*

**Queue test event** appears once at least one rule exists.

#### Troubleshooting

**I queue a test event and no Test security event row appears**
- **Cause:** No turned-on rule has **Device offline** checked, or its channel shows **ERROR**. A rule also sends the same event only once a minute, so a second test within a minute sends nothing.
- **Solution:** Check the rule's switch and its **Event types**, wait a minute, then click **Queue test event** again.

### Edit an alert rule

Edit a rule to change its channel, its severity or its events. A rule that is turned off stays turned off.

1. Go to **Alert Integration**, then on the rule's row under **Alert rules**, click the **Edit rule** icon (the pencil).
   *The Edit alert rule dialog opens.*
2. Change the rule's **Rule name**, **Destination**, **Minimum severity** or **Event types**.
3. Click **Save changes**.

### Turn an alert rule on or off

Turn a rule off to stop its alerts for a while, such as during planned maintenance on your devices. The rule keeps its settings, and you can turn it on again at any time.

1. Go to **Alert Integration**, then on the rule's row under **Alert rules**, turn off the switch at the right end of the row.
   *The rule sends no alerts until you turn the switch on again.*

### Delete an alert rule

Delete a rule when its alerts are no longer needed. To stop them only for a while, [turn the rule off](#turn-an-alert-rule-on-or-off) instead.

> **Warning:** Deleting a rule cannot be undone. To send the same alerts again, create the rule again.

1. Go to **Alert Integration**, then on the rule's row under **Alert rules**, click the **Delete rule** icon (the bin).
2. In the dialog, click **Delete**.

## Recent deliveries

### Check recent deliveries

Check the deliveries when a channel did not receive an alert you expected. The list shows the 50 most recent alerts and tests, newest first.

1. Go to **Alert Integration**, then scroll down to **Recent deliveries**.
2. (Optional) To see deliveries sent since the page opened, click the **Refresh** icon, beside the heading.
3. (Optional) To narrow the list, use the boxes under the column headings:
   - **Event**: enter part of the event's title or type, for example `device.offline`.
   - **Destination**: enter part of the channel's display name.
   - **Status**: select a status, for example **dead**.

Each delivery has one of these statuses:

| Status | What it means |
| --- | --- |
| **pending** | The alert is waiting to be sent, or to be sent again after a failed attempt. |
| **processing** | Sentritec One is sending the alert now. |
| **delivered** | The channel received the alert. |
| **dead** | The alert did not arrive and is not sent again. |

**Attempts** gives the number of times Sentritec One tried to send the alert. When Slack or Microsoft Teams is busy or cannot be reached, Sentritec One tries up to 5 times.

#### Troubleshooting

**A delivery is dead**
- **Cause:** Slack or Microsoft Teams refused the alert, or did not answer after 5 attempts.
- **Solution:**
  1. On the channel's card under **Destinations**, click **Send test**. The reason for a failure appears in red on the card.
  2. If the test fails, paste a new webhook URL into the channel. See [Edit a channel](#edit-a-channel).

**An event happened, but no delivery appears**
- **Cause:** No turned-on rule matches the event. The rule may be turned off, miss the event type, or set a higher **Minimum severity**. A channel that shows **ERROR** also receives no alerts.
- **Solution:** Check the rule's switch and its settings. See [Edit an alert rule](#edit-an-alert-rule).
