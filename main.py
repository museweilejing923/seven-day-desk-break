"""Seven-day desk-break plan: five gentle minutes a day, no equipment."""
import os, sys
ENTRY = "Seven days, five minutes each, no equipment. Move gently and stop if anything hurts. Day 1 — Neck and shoulders: slow neck half-circles 30 seconds each side, shoulder rolls 1 minute, cross-body arm stretch 30 seconds each side, slow breaths 1 minute. Day 2 — Eyes: look 20 feet away for 20 seconds, blink slowly 10 times, cover eyes with warm palms 30 seconds; repeat twice. Day 3 — Posture: sit tall, squeeze shoulder blades 5 seconds ×6, hold the chair back for a chest opener 30 seconds, chin tucks ×8. Day 4 — Legs: march in place 1 minute, calf raises ×12, standing knee lifts ×10, ankle circles both ways. Day 5 — Wrists: wrist circles, finger spreads ×10, prayer stretch 20 seconds each way. Day 6 — Back: seated cat-cow ×6, seated twist 20 seconds each side, stand and reach tall 30 seconds. Day 7 — Reset: box breathing 4-4-4-4 for 2 minutes, shake out arms and legs 30 seconds, walk to get water and back."
MAX_LEN = 1000
OUTPUT_NAME = "entry.txt"
REQUIRED_PARTS = ("Day 1", "Day 7", "box breathing", "no equipment")
DAYS = ("Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the plan fits the gate shape."""
    if line.strip() == "": reject("plan is blank")
    if line != line.strip(): reject("plan carries edge whitespace")
    if len(line) > MAX_LEN: reject(f"plan runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("plan carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("plan is not encodable as UTF-8")
def validate_days(line):
    for number, day in enumerate(DAYS, 1):
        if day not in line: reject(f"plan is missing day {number} ({day})")
def validate_voice(line):
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"plan must keep {part}")
    validate_days(line)
def check_entry(line):
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
