# Demo: onboard triage

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every reading, priority, and power value in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 triage_demo.py

## What it does

1. It receives 11 invented readings, each with an identifier, a priority, and a power cost.
2. Intake rejects a duplicate item, a missing identifier, a missing priority, and an unknown priority, which leaves 7 accepted readings.
3. It considers accepted readings in priority order against a power budget of 40.
4. It reports reading 1, reading 2, and reading 3 as processed onboard, with power used of 35.
5. It reports reading 4, reading 5, reading 6, and reading 7 as queued for later handling. It sends no transmission, and the transmissions sent count stays at zero.

## Expected result

Seven readings are accepted and four are rejected, one for each named reason. Three readings are processed onboard and four are queued. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Arthel product and not flight software. It processes no real satellite data, reads no live feed, models no thermal behaviour in detail, and sends nothing to any ground system.
