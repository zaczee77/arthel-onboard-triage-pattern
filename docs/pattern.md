# Pattern note: triage readings before spending power

## Why triage happens at intake

Processing is the scarce step, not collection. Once a reading has been processed, its power cost is spent and cannot be returned. Checking identifier, priority, and fit at intake puts the decision before the spend, where a reading can still be queued at no cost beyond waiting.

## Why priority order comes before budget order

The earliest reading to arrive is not always the reading that matters most. Sorting accepted readings by priority gives critical readings first claim on the budget, and routine readings use what remains. Bulk readings wait by design, because their value does not depend on being processed in the current pass.

## Why each unit of power is spent once

A budget only means something when spending is tracked as it happens. The demo keeps a running total and admits a reading only when its full cost fits what remains. A reading that partly fits is queued whole, so the plan never reports processing that the budget cannot finish.

## Why a rejected reading is never processed

A reading with no identifier cannot be tracked, and a reading with a repeated identifier would be counted twice. A reading with no priority, or a priority nobody defined, cannot be placed in the order. Naming the reason for each rejection lets the source fix the record and resubmit it, instead of the gap surfacing later as a missing result.

## Why the check sends nothing

Triage is a planning step. Sending is a separate step with its own constraints and its own confirmation. Keeping the transmissions sent count at zero makes that boundary explicit and keeps a planning demo from standing in for a communication flow it does not model.

## What the demo models

1. A reading list with identifiers, priorities, and power costs.
2. A known priority list held in one place.
3. Intake checks for identifier presence, duplicates, priority presence, and known priority.
4. Priority ordering of accepted readings.
5. A power budget with a running total of power used.
6. An onboard list and a queued list.
7. A count of transmissions sent, which stays at zero.

## What the demo does not model

1. Real sensor data. The demo reads no live feed of any kind.
2. Thermal behaviour in detail. The demo models a power budget only.
3. A downlink flow. The demo sends nothing and schedules nothing.
4. Flight rules. The demo encodes no mission or safety requirement.

## Grounding

The pattern connects to Arthel, a space native compute concept and interactive prototype by Nirmeet Rao, processing satellite data close to its source with sensor side computing and the ArthelOS runtime for constrained power, thermal, and communication conditions. No metrics, users, or outcomes are claimed for Arthel. The demo is framed as a reference demo only, and the readings, priorities, and power values in the demo are invented for illustration.
