#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Writes one complete short story to /output/entry.txt (UTF-8, 1-1000 chars).
Deterministic, stdlib only, no network.
"""
import os

STORY = (
    "Every evening, old Tomas climbs the hill behind his village carrying a jar of fireflies. "
    "At the top he opens the lid, and they rise like a slow golden river, lighting the path "
    "for the children walking home in the dark. The village calls him crazy. Tomas does not mind. "
    "He has done this for fifty years, ever since the night his little daughter Lila, afraid of "
    "the dark, begged him to bring the stars down so she could hold one. Lila is gone now, grown and far away, "
    "a voice on the phone on birthdays. Tonight the jar is empty. Tomas climbs anyway, opens the "
    "lid, and waits in the dark. Then, one by one, lights bloom across the whole valley below: "
    "every window, every porch, every child's torch, lit in answer, until the whole valley glows "
    "like a sky that fell to earth. He laughs through his tears. "
    "The stars, it turns out, had learned the way home."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = STORY
    assert 1 <= len(text) <= 1000, f"story is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "story must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
