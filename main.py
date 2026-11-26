#!/usr/bin/env python3
"""The Dog Reviews the Mailman — one funny one-line review, under 200 chars."""

import os

LINE = "One star. Every day he shoves paper through MY door, ignores my very clear barking, then runs away. Rude. I will be waiting at the gate tomorrow. Would bite again."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
