---
title: Change Organisation Settings
portal: User Admin Portal
section: Account and settings
order: 1
summary: Keep your organisation's registration, address and contact email up to date, and set the timezone and date format Sentritec One shows times in.
permission: "**General**, under **Settings**"
checked: live
---

The **General** page holds your organisation's details on the **Organization Profile** card, and its timezone and date format on the **Preferences & Policies** card.

## Change your settings

### Change your organisation's details

Change your organisation's details when its registration, address or contact inbox changes. The registration details are used on contracts and invoices. Sentritec sends billing and system notifications to **Contact email**.

1. Go to **Settings › General**, then click **Edit** on the **Organization Profile** card.
2. On the **Organization Profile** card:
   1. In **Registration No.**, enter your organisation's company registration number, for example `1456789-K`.
   2. In **Registered Name**, check your organisation's name. A change renames your organisation for every admin. The name is shown at the top of each page, on **My Profile**, where admins select an organisation, and in report headers.
   3. In **Address**, enter the street address of your registered office, for example `Level 12, Menara TechHub, Jalan Tun Razak`.
   4. Select the **Country**, then the **State**. Changing **Country** clears **State**. For **Hong Kong**, enter the state in **State / Province**.
   5. Enter the **City** and **Postcode**.
   6. (Optional) In **Website**, enter your organisation's website, for example `https://www.example.com`.
   7. In **Contact email**, enter the inbox for billing and system notifications, for example `facilities@example.com`.

   ![The Organization Profile card in edit mode, filled in with Registration No. 1456789-K and an address in Kuala Lumpur, 50400](ui/manage-general-settings/change-your-organisations-details/02-organization-profile.webp)

3. Click **Save Changes**.

To leave without changing anything, click **Cancel**.

#### Troubleshooting

**A red message appears under a field**

- **Cause:** The message says what to fix:
  - **… is required.**: the field is empty.
  - **… must be at most … characters.**: the value is too long.
  - **Must be a valid http(s) URL.**: **Website** is not a web address, such as `https://www.example.com`.
  - **Must be a valid email address.**: **Contact email** is not one email address.
- **Solution:** Correct the field, then click **Save Changes** again.

**Edit is greyed out**

- **Cause:** Your admin role allows you to view **General** but not to edit it. The page says you have read-only access to settings.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **General**, under **Settings**.

### Change the timezone and date format

Change the timezone when your organisation works in another one, and the date format to the one your admins prefer. Sentritec One shows the timestamps on its admin pages and in reports in this timezone and format. The timezone also sets when a user's validity period starts and ends, and the **Time of day** of scheduled reports.

1. Go to **Settings › General**, then click **Edit** on the **Preferences & Policies** card.
2. On the **Preferences & Policies** card:
   1. In **Timezone**, select your organisation's timezone. A new organisation starts on **Asia/Kuala_Lumpur (+08:00)**.
   2. In **Date & time format**, select the format, for example **DD/MM/YYYY HH:mm**. A new organisation starts on **MM/DD/YYYY hh:mm A**. See [Date and time formats](#date-and-time-formats).

   ![The Preferences & Policies card in edit mode, with Timezone Asia/Kuala_Lumpur (+08:00) and Date & time format DD/MM/YYYY HH:mm](ui/manage-general-settings/change-the-timezone-and-date-format/02-preferences-and-policies.webp)

3. Click **Save Changes**.

To leave without changing anything, click **Cancel**.

#### Date and time formats

**Date & time format** has five options. This is how each shows 9 April 2026 at 2:30 in the afternoon:

| Format | Example |
| --- | --- |
| **YYYY-MM-DD hh:mm:ss A** | 2026-04-09 02:30:00 PM |
| **YYYY-MM-DD HH:mm** | 2026-04-09 14:30 |
| **DD/MM/YYYY HH:mm** | 09/04/2026 14:30 |
| **DD MMM YYYY hh:mm A** | 09 Apr 2026 02:30 PM |
| **MM/DD/YYYY hh:mm A** | 04/09/2026 02:30 PM |

#### Troubleshooting

**Edit is greyed out**

- **Cause:** Your admin role allows you to view **General** but not to edit it. The page says you have read-only access to settings.
- **Solution:** Ask your Full Access Admin to give your role **Edit** on **General**, under **Settings**.
