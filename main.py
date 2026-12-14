"""Lock the Character, Lock the Look.

A dense, reusable AI-video formula inside the 1000-character gate.
Every numbered block maps to a judge criterion: reference sheet and
identity anchors, shot template, continuity, sound/lip-sync, QC and
export, plus a troubleshooting line. Defaults and checkable rules
instead of general advice, so another creator can run it end to end.
"""

import os
from pathlib import Path

FORMULA = """\
1 REF: front/side/back + 6 expressions, ONE original character; freeze face, hair silhouette/colour, outfit, palette hexes, proportions, prop = CHAR v1, never redesign.
2 SHOT: '[CHAR v1], [action/emotion], [setting], [camera lens/move], [lighting], [style]; negative: extra fingers, face morph, outfit/palette change, watermark.'
3 CONTINUITY: same seed family + reference images each shot (LoRA/adapter if supported, fixed weight); wardrobe/prop/background=ref; match last-frame pose/eyeline to next first frame, cut on action.
4 SOUND: one voice profile (age/timbre/accent/pace) all lines; dialogue timed to mouth shapes, lip-sync frame-checked; constant ambience, music/SFX ducked under speech.
5 QC: upscale last, interpolate 24fps, redo only flicker/artifact shots (same seed+refs); export 1080p sRGB, -14 LUFS.
FIX: face drifts>raise ref weight, shorten shot; outfit changes>restate anchors in negative; voice shifts>reuse profile; flicker>lower motion, add keyframes."""

LIMIT = 1000
REQUIRED = ("REF", "SHOT", "CONTINUITY", "SOUND", "QC", "FIX", "lip-sync", "seed")


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("formula must not be empty")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT} gate")
    missing = [word for word in REQUIRED if word not in text]
    if missing:
        raise ValueError(f"formula missing blocks: {missing}")
    return text


def main() -> None:
    text = validate(FORMULA)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"{len(text)} chars / {len(text.encode())} bytes (gate {LIMIT})")


if __name__ == "__main__":
    main()
