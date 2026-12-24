# Onboard triage pattern

A pattern note and a small runnable reference demo for deciding which sensor readings are processed close to their source and which readings wait in a queue when power and communication are constrained. The pattern connects to Arthel, a space native compute concept and interactive prototype by Nirmeet Rao. Arthel processes satellite data close to its source, with sensor side computing and the ArthelOS runtime, for constrained power, thermal, and communication conditions.

## The problem

A satellite collects more readings than it can process or send at once. Power spent on a low value reading is power that a critical reading cannot use later in the same pass. A reading with no priority recorded cannot be placed in any order at all. A reading counted twice can be processed twice, which wastes the same scarce budget the triage exists to protect.

The fix is to triage at intake, before any processing runs. A reading needs an identifier and a priority inside a known set. Accepted readings are considered in priority order. Critical and routine readings are processed onboard only while the power budget lasts. Bulk readings wait in the queue for later handling, and any reading that does not fit the budget joins them. Nothing is transmitted by the check itself, so the queue stays a plan rather than an action.

## What the pattern requires

1. Every reading carries an identifier, a priority, and a power cost.
2. Intake rejects a reading with no identifier as a missing identifier and a repeated identifier as a duplicate item.
3. Intake rejects a reading with no priority as a missing priority and a priority outside the known set as an unknown priority.
4. The known priority list is held in one place, so every reading is judged against the same set.
5. Accepted readings are considered in priority order, with critical before routine and routine before bulk.
6. A critical or routine reading is processed onboard only when its full power cost fits the remaining budget.
7. Bulk readings are queued for later handling and are never processed onboard in this check.
8. A reading that does not fit the budget is reported as queued, with no partial processing.
9. No transmission is sent by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 11 invented readings into the check. Seven readings are accepted, four are rejected for four named reasons, three readings are processed onboard, and four readings are queued. It reports power used of 35 out of a budget of 40, and the transmissions sent count stays at zero. All of its built in checks pass.

The docs folder holds the pattern note: why triage happens at intake, why each unit of power is spent once, and what the demo does and does not model.

## What this is not

This demo is not the Arthel product and it is not flight software. It works on invented readings in memory only, reads no file from disk, and contacts no satellite or ground system. A real system would add the steps this demo does not model, such as live sensor data, thermal limits in detail, and an actual downlink flow. None of those are modeled here. No metrics, users, or outcomes are claimed for Arthel.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
