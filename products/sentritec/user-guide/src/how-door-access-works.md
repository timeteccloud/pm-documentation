---
title: How door access works
portal: User Admin Portal
section: Doors and access
order: 0
summary: Who can open which door, and when, in two pictures.
---

Access levels decide who can open a door. A door's schedule and its access level together decide when.

## Who can open a door

An access level lets its user groups open its doors at set times. A user opens a door when one of their user groups is assigned an access level that covers it.

![](figures/how-door-access-works/who-opens-a-door.svg)

## When a door opens

A credential opens a door only when the door's schedule and the access level both allow it. A door with no schedule is **Access Controlled** at all times: it stays locked, and a credential unlocks it.

![](figures/how-door-access-works/both-must-allow.svg)

## Where to set them

- Access levels and doors: [Manage doors and access levels](manage-doors-and-access-levels.html)
- Door schedules and exceptions: [Manage schedules](manage-schedules.html)
- A lockdown scenario locks a prepared list of doors in one action: [Create a lockdown scenario](manage-doors-and-access-levels.html#create-a-lockdown-scenario)
