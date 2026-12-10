#!/usr/bin/env python3
"""Entry for make.fun's "SOL Tomorrow: The Sharpest One-Line Call" bounty."""
import os
LINE = 'SOL closes tomorrow at $148.60: ETF inflows keep absorbing validator unlocks while spot volume holds above the 20-day average, and short covering into the weekend does the rest.'
def main():
    # Gate: exactly one non-blank sentence naming level, day and catalyst.
    assert "\n" not in LINE and LINE.strip()
    assert "$148.60" in LINE and "tomorrow" in LINE
    assert len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt","w",encoding="utf-8") as f: f.write(LINE)
if __name__=="__main__": main()
