[← Tharun Sivakumar](https://github.com/seesivakumar717) · [Email triage case](./email-triage.md)

# Did the failed login lead to a shell?

**Decision — The two events belong to different sessions.** The first session closed after a failed login. A second session reached the honeypot's simulated shell.

## The evidence

I set up Cowrie on Ubuntu to study SSH activity in a lab. This example uses fictional events and shortened session IDs so you can follow the investigation without exposing any real logs.

| Elapsed time | Session | Event |
| :--- | :---: | :--- |
| 00:00 | A | Connection opened |
| 00:03 | A | Login failed |
| 00:04 | B | Connection opened |
| 00:06 | B | Login accepted by the honeypot |
| 00:07 | A | Connection closed |
| 00:09 | B | Honeypot recorded a command |

## How I read the timeline

A time-ordered list puts the failed login just three seconds before the successful one. Grouping the same events by session ID changes the story.

- **A** ended without an accepted login or recorded command.
- **B** had its own connection, an accepted login and command activity.

A session ID identifies a connection. These records alone can't establish whether one person controlled both sessions.

## What I would hand off

I would preserve session B's command log and timestamps for a closer look. Cowrie simulates a shell, so the recorded command alone doesn't establish that the underlying Ubuntu host ran it. I would compare the host's own authentication and process logs before reporting a host compromise.

[Read the email case →](./email-triage.md)
