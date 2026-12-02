# Server

> **Category:** Commands / Objects

### serverMinutes
**Usage:** `m_context.serverMinutes`
**Example:** `m_context.serverMinutes`

returns number from 0-59 indicating current time in minutes according to server

### serverHours
**Usage:** `m_context.serverHours`
**Example:** `m_context.serverHours`

returns number from 0-23 indicating current time in hours according to server

### maintenanceStart
**Usage:** `m_context.maintenanceStart`
**Example:** `m_context.maintenanceStart`

if positive then it contains expected time when maintenance starts (timestamp in milleseconds since 1/1/1970).

after maintenance has occurred and until maintenance warnings are issued again, this variable will return 0.
