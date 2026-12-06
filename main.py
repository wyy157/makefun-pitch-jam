"""The Hundred-Play Pitch Jam - make.fun entry.

Writes a four-line pitch for an original game idea to /output/entry.txt.
Counts (verified by running the module): 598 characters total (four lines joined with
three newline separators, no trailing newline) and 109 words.
Gate requires 1-800 characters; task requires at most 120 words.
"""

import os

PITCH_LINES = [
    "Name: The Sound Thief",
    "Hook: You steal sounds instead of things \u2014 pocket a doorbell's ding, a dog's bark, or a kettle's whistle, then replay them elsewhere to mislead guards and slip past.",
    "Core loop: In the first 30 seconds you crouch in a dark hallway, hold to record the grandfather clock's tick, then play it back down the corridor so the guard walks away while you slip through the door.",
    "Why replay: Every house is rebuilt nightly with new rooms, new sounds, and new guard routes, and stolen sounds sell on a nightly black market whose prices swing, so each run tempts you to try one more house.",
]

PITCH = "\n".join(PITCH_LINES)


def main():
    # Gate checks: 1-800 characters, at most 120 words, exactly 4 lines.
    assert len(PITCH_LINES) == 4, f"pitch must be 4 lines, got {len(PITCH_LINES)}"
    assert 1 <= len(PITCH) <= 800, f"character count out of range: {len(PITCH)}"
    word_count = len(PITCH.split())
    assert word_count <= 120, f"word count out of range: {word_count}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote /output/entry.txt: {len(PITCH)} characters, {word_count} words")


if __name__ == "__main__":
    main()
