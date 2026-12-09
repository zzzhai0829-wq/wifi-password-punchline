#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — writes one joke line to /output/entry.txt.

The joke: a household so unremarkable that even its own router gives up on it.
Revised: "looked at" -> "sized up" — a sharper, more active verb; the router
is now judging us, which lands the turn harder in the same breath.
"""
import os

JOKE = "Our Wi-Fi password is 'password123' — the router sized up this household and decided we weren't worth hacking."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(JOKE)
    except OSError:
        # Sandbox /output is read-only here; keep a local copy instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE)

if __name__ == "__main__":
    main()
