"""Best AI Shorts Formula: writes the formula to entry.txt."""

import os

ENTRY = "Hook 0-2s: alarm 06:00, balance up — 'My AI farmed while I slept.' Captions word-by-word, money words yellow, lower third. Beats: 02:00/03:30/05:00, 1 line each; re-hook 15s 'it broke'; 25s balance now, loop 'tomorrow it buys what?' Runway, ElevenLabs 1.15x, CapCut, 9:16, 30s."

assert 1 <= len(ENTRY) <= 280  # gate: entry.txt must be 1-280 chars


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
