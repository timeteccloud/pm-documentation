"""
The glossary for every SRS.

One list, shared by all the documents. Terms used to live in each
generator, so a term appearing in two documents was written twice and
drifted: Geofence said "around a site" in one and "around a building"
in another, Enum had three wordings, KIV four. Every shared term
differed from every other copy.

A generator writes:

    GLOSSARY = glossary()

and gets all of it. A reader moving between documents meets the same
definition everywhere, and a term is corrected in one place.

Entries follow the glossary rule in the template: define a THING, in
the shape 'A <category> that <what sets it apart>.', plus at most one
more sentence carrying the fact that stops a misreading. Not behaviour
(that is an FR), not a constraint (that is a business rule), and never
the values of an enum.
"""

TERMS = {
    'Access exception':
        'A set of dates on which its own Access Granted windows replace '
        'those of the access levels it applies to.',
    'Access Granted window':
        'A stretch of hours on one row of an access level or access '
        'exception grid during which its doors open for a valid credential. '
        'Every other hour is No Access.',
    'Access level':
        'A named set of doors and the times its user groups may open them.',
    'Normal user':
        'A user who opens doors but does not operate the portal.',
    'Access level schedule':
        'The Access Granted windows an access level repeats every week. '
        'Every other time is No Access.',
    'Access mode':
        'The door state a time block sets, selected under Access Mode in a '
        'schedule grid.',
    'Admin':
        'A user who operates the portal. Every admin is also a user in '
        'Users.',
    'Admin role':
        'A named set of permissions. An admin holds exactly one.',
    'Auto-lock delay':
        'The number of seconds a door remains unlocked after it is opened, '
        'before it locks again.',
    'App access':
        'The permission that lets a user unlock doors with the Sentritec Pass '
        'app. Separate from door access, which covers every credential.',
    'Building':
        'A structure at a real street address inside a site. A building '
        'groups floors, and its address, geofence and Wi-Fi allow-list are '
        'entered on it.',
    'Bulk-actions bar':
        'The toolbar shown above the table while rows are selected; each '
        'action applies to every selected row.',
    'Card':
        'a panel on the Dashboard covering one subject, such as Device or '
        'Door.',
    'CCTV':
        'Security cameras linked to doors. Not implemented yet.',
    'Company directory':
        'The organisation’s identity provider (IdP), such as '
        'Microsoft Entra ID or Google Workspace.',
    'Credential':
        'A means of opening a door: a PIN, a keycard, the user’s face, or '
        'the Sentritec Pass app, shown on a door as Mobile App.',
    'Credential gap':
        'A user can reach a door through a group but does not hold the '
        'credential the door requires.',
    'CSV':
        'A plain-text spreadsheet format, one user per row; used for '
        'import.',
    'Custom role':
        'Any admin role created in this module, as opposed to the system '
        'role Full Access Admin.',
    'Danger permission':
        'A permission with a real-world consequence, such as opening a door '
        'or running a lockdown; marked amber so it is granted deliberately.',
    'Direct parent':
        'The level immediately above: a door’s floor, a '
        'floor’s building, a building’s site.',
    'Door exception':
        'A set of dates on which its own time blocks set the door state at '
        'the doors it applies to, in place of their door schedule.',
    'Door schedule':
        'A week of time blocks that sets the state of the doors it is '
        'assigned to.',
    'Door state':
        'The behaviour of a door at a given time, such as Unlocked or '
        'Locked. A time block sets it through its access mode.',
    'Device type':
        'The model of the reader at a door. It determines which credentials '
        'the door accepts.',
    'Door':
        'One entry point on a floor, and the reader that controls it.',
    'Door type':
        'Whether a door is controlled by one reader or by two. A Standard '
        'Door has one reader; an In / Out Door has an entry reader and an '
        'exit reader.',
    'Enum':
        'A field with exactly one value from a fixed list. The valid values '
        'are named in the Rules column.',
    'External ID':
        'A stable identifier from the HRIS or IdP, such as an employee '
        'number; import matches on it first.',
    'Filter':
        'A control under a column heading that hides every row not '
        'matching it.',
    'Floor':
        'A level inside a building. A floor contains doors.',
    'Free passage':
        'An Unlocked window on a door schedule: anyone may walk through, '
        'with no credential.',
    'Feature':
        'One thing inside a module that a role can be granted: a page such '
        'as Doors, or something an admin does there such as Remote Unlock.',
    'Full Access Admin':
        'The system role. It has access to everything and cannot be changed '
        'or deleted.',
    'Geofence':
        'The circle around a building’s map pin, set by its Geofence '
        'radius.',
    'Group membership':
        'The link that places a user in a user group and grants them its '
        'door access.',
    'Holiday':
        'A named date in a holiday calendar. A holiday changes no door state '
        'on its own.',
    'Holiday calendar':
        'A named list of holidays for one place, such as HQ Kuala Lumpur. A '
        'door or access exception can use its holidays as the exception’s dates.',
    'Held open':
        'a door left open longer than its 60-second limit.',
    'Invitation':
        'The email that asks a user to download the Sentritec Pass app '
        'and shows the email address they sign in with.',
    'Lockdown scenario':
        'A list of doors prepared before an incident, with the user groups '
        'that may activate it, release it and unlock its doors.',
    'Module':
        'One section of the permission catalogue: Organization, Devices, '
        'Users, Doors / Access Levels, Schedules, Temporary Keys, Reports, '
        'Settings, and Privacy & Personal Info.',
    'Occupancy':
        'the number of users on site at a point in time.',
    'On alarm':
        'a door forced open or tampered with, and not yet cleared.',
    'Override':
        'A door state set on one door for a selected time, in place of its '
        'door schedule.',
    'Permission':
        'One grant on one feature: a View, an Edit, or both. A feature the '
        'admin does, such as a remote unlock, has an Edit only.',
    'Personal information':
        'The details a role may see and change about a user: their email, '
        'photo, credentials, app settings and door history.',
    'Pop-up':
        'a window that opens over the Dashboard and closes without leaving '
        'the page.',
    'Placed door':
        'A door assigned to a floor. Only placed doors are listed on the '
        'Doors tab.',
    'Portal access':
        'The right to sign in to Sentritec One and operate it. Separate '
        'from door access.',
    'Reader':
        'The device at a door that a user presents a credential to. A '
        'reader is registered in Devices and opens no door until it is '
        'placed on a floor.',
    'SCIM':
        'The protocol that syncs users and groups from the company '
        'directory; records provisioned this way are marked SCIM.',
    'Scope':
        'The part of the organisation the Dashboard is showing: all sites, '
        'one site, or one building.',
    'Site':
        'One physical location an organisation controls, such as an office, '
        'a tower or a campus. A site is the top level of the structure and '
        'groups buildings.',
    'Source':
        'The origin of a record: Manual (created in Sentritec One) or SCIM '
        '(synced from the company directory).',
    'Time block':
        'A stretch of time on one day of a door schedule or door exception, '
        'with one door state, such as Unlocked from 8 AM to 5 PM on Monday.',
    'Tooltip':
        'a small label that appears while pointing at an item.',
    'Unassigned':
        'The state of a provisioned device that is not yet placed on a '
        'floor. The Dashboard lists these as Unassigned devices.',
    'Uptime':
        'the share of time devices were online.',
    'User Admin':
        'A customer administrator who manages the organisation in Sentritec '
        'One.',
    'User group':
        'A named set of users assigned access levels; every member opens '
        'the doors those levels grant.',
    'Validity period':
        'The date range within which a user may open doors.',
    'Roll call':
        'A list of the people on a site at one moment, started by an admin '
        'from a roll call template, showing who is Safe and who is still '
        'Unknown. It is '
        'separate from a lockdown.',
    'Roll call template':
        'A saved set of roll call settings for one site: its Entrance Doors, '
        'Exit Doors, Start Time and the users notified.',
    'Entrance Door':
        'A door a roll call template names as a way into its site.',
    'Exit Door':
        'A door a roll call template names as a way out. Not the same as an emergency exit on a floor plan.',
    'Counting window':
        'The stretch of time before a roll call starts in which coming in at '
        'an Entrance Door puts a person on the roll call. The template’s '
        'Start Time sets where it begins.',
    'Temp key holder':
        'A visitor who opens doors with a temporary key from the Temporary '
        'Keys module, rather than as a user.',
    'Wi-Fi allow-list':
        'The networks whose connection counts as on-premises for app '
        'unlocks at a building.',
}


def glossary():
    """Every term, sorted for display. Shared by every SRS."""
    return sorted(TERMS.items(), key=lambda e: e[0].lower())
