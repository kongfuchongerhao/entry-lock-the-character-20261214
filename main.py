"""Emit the Lock the Character, Lock the Look formula.

The text is a compact production recipe for short AI-animated stories:
it fixes one original character on a reference sheet, gives a fill-in
shot prompt, and then pins continuity, voice, finishing and repairs
to checkable defaults a first-time creator can follow shot by shot.
"""

import os
from pathlib import Path

# Six numbered blocks, one per judging concern, kept under the gate.
LINES = [
    "1 REF SHEET: original hero front/side/back + 6 expressions; freeze CHAR v1: face, hair silhouette+colour, outfit, palette hexes, proportions, prop. Never redesign.",
    "2 SHOT: '[CHAR v1], [action+emotion], [setting], [lens+camera move], [lighting], [style]; negative: face morph, outfit/palette change, extra fingers, watermark.'",
    "3 CONTINUITY: same seed family + ref images each shot; LoRA/adapter at fixed weight if supported; wardrobe/prop/background=sheet; match pose/eyeline across cuts, cut on action.",
    "4 SOUND: one voice profile (age/timbre/accent/pace) all lines; dialogue timed to mouth shapes, lip-sync frame-checked; steady ambience, music/SFX cued to action, ducked.",
    "5 QC/EXPORT: re-roll only flicker/artifact shots (same seed+refs, less motion); upscale last, interpolate 24fps; export 1080p sRGB, -14 LUFS; check end frames.",
    "FIX: drift>raise ref weight, shorten shot; outfit swap>anchors in negative; voice shift>reload profile; flicker>keyframes, less motion.",
]

GATE = 1000
BLOCKS = ("REF SHEET", "SHOT", "CONTINUITY", "SOUND", "QC/EXPORT", "FIX")


def build() -> str:
    text = "\n".join(LINES)
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"formula is {len(text)} chars, gate is {GATE}")
    absent = [name for name in BLOCKS if name not in text]
    if absent:
        raise ValueError(f"missing blocks: {', '.join(absent)}")
    return text


def main() -> None:
    formula = build()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(formula + "\n", encoding="utf-8")
    print(formula)
    print(f"-- {len(formula)} chars, {len(formula.encode())} bytes, gate {GATE}")


if __name__ == "__main__":
    main()
