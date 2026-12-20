---
title: How Door Access Works
portal: User Admin Portal
section: Access control
order: 0
summary: Learn who can access which door, and when, in two pictures.
checked: live
---

Access levels decide who can access a door. A door's schedule and its access level together decide when.

## Who can access a door

An access level gives its user groups access to its doors at set times. A user can access a door when one of their user groups is assigned an access level that covers it.

![](figures/how-door-access-works/who-opens-a-door.svg)

## When a door opens

A credential gives access only when the door's schedule and the access level both allow it. A door with no schedule is **Access Controlled** at all times: it stays locked, and a credential unlocks it.

There are two exceptions to the hours:

- **Remote Unlock** in the Sentritec Pass app unlocks a door the person's access level covers, at any hour.
- A guest's temporary key works at any time between its **Valid From** and **Valid To**.

Neither opens a door that is **Locked** or in a lockdown.

![](figures/how-door-access-works/both-must-allow.svg)

## Where to set them

- Doors: [Doors](manage-doors-and-access-levels.html)
- Access levels: [Add and Modify Access Levels](manage-access-levels.html)
- Door schedules and exceptions: [Door Schedules and Exceptions](manage-schedules.html)
- A lockdown scenario locks a prepared list of doors in one action: [Create a lockdown scenario](prepare-for-an-incident.html#create-a-lockdown-scenario)
