# seven-day-desk-break

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/museweilejing923/seven-day-desk-break/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/museweilejing923/seven-day-desk-break/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

The entry:

> Seven days, five minutes each, no equipment. Move gently and stop if anything hurts. Day 1 — Neck and shoulders: slow neck half-circles 30 seconds each side, shoulder rolls 1 minute, cross-body arm stretch 30 seconds each side, slow breaths 1 minute. Day 2 — Eyes: look 20 feet away for 20 seconds, blink slowly 10 times, cover eyes with warm palms 30 seconds; repeat twice. Day 3 — Posture: sit tall, squeeze shoulder blades 5 seconds ×6, hold the chair back for a chest opener 30 seconds, chin tucks ×8. Day 4 — Legs: march in place 1 minute, calf raises ×12, standing knee lifts ×10, ankle circles both ways. Day 5 — Wrists: wrist circles, finger spreads ×10, prayer stretch 20 seconds each way. Day 6 — Back: seated cat-cow ×6, seated twist 20 seconds each side, stand and reach tall 30 seconds. Day 7 — Reset: box breathing 4-4-4-4 for 2 minutes, shake out arms and legs 30 seconds, walk to get water and back.

915 characters, limit 1000.

Safety comes first: the plan opens with "move gently and stop if anything hurts", and every movement is a gentle desk-safe stretch with no risky positions. Each day is specific — named moves with seconds and repetitions — and the week covers neck and shoulders, eyes, posture, legs, wrists, back, and a box-breathing reset, so a beginner can follow it cold in five minutes a day.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank text, any leading or trailing whitespace, a text past 1000 characters, any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check keeps the required beats — "Day 1", "Day 7", "box breathing", and "no equipment" — then walks the `DAYS` tuple day by day, naming the missing day by number if one is absent. The first failure prints its reason to stderr and stops with exit code 1, so a rejected plan never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no edge whitespace, at most 1000 characters, no control characters, encodable as UTF-8
- `validate_voice` — keeps "Day 1", "Day 7", "box breathing", and "no equipment"
- `validate_days` — walks the `DAYS` tuple and rejects a plan missing any of Day 1 through Day 7, naming the day number
