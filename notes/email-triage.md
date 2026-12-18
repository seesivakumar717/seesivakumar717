[← Tharun Sivakumar](https://github.com/seesivakumar717) · [Defence Cyber Shield](https://github.com/seesivakumar717/Defence-cyber-shield)

# Why did one email score 66/100?

**Decision — Escalate for review.** My detector marked this test message as high risk. The score tells me how many points the rules assigned. It doesn't tell me the probability that the message is fraudulent.

## What I tested

This test passes a fictional message directly to `analyze_text()` to check the scoring rules separately from OCR.

> Urgent: final notice. Account suspended. Reset your password immediately.

| Matched text | Points |
| :--- | ---: |
| “urgent” · “final notice” · “immediately” | 25 |
| “account suspended” · “suspended” | 21 |
| “reset your password” · “password” | 20 |
| **Total** | **66** |

The portal creates an incident when the score exceeds 60. This test ran the scorer alone, so it didn't create an incident.

## What changed my interpretation

I counted **seven matches** in one short message. Two pairs overlap. The rule for “password” fires inside “reset your password,” and “suspended” fires inside “account suspended.”

As a cross-check, keeping only the longer match in each pair would bring the score to **49**. That would put the same message in the medium band. The current detector still returns 66.

## What I would hand off

The message pressures the reader to reset a password. I would flag the overlapping rules in my report and ask for the original email through the reporting channel. A screenshot alone leaves the sender's authentication results and any hidden link destination unverified.

**Next test** — Compare the current scoring rules with a version that counts each overlapping phrase once, using both legitimate account notices and known phishing samples.

[Scoring code](https://github.com/seesivakumar717/Defence-cyber-shield/blob/db1be865473be074ee153092f187d5304f307d8a/phishing_detector.py) · [SSH case →](./ssh-sessions.md)
