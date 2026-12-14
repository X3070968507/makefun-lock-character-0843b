"""Build the entry text for the make.fun contest 'Lock the Character, Lock the Look'.

The program emits a single compact, reusable production recipe for a short
animated story.  It is deliberately written as checkable defaults rather
than advice: a frozen character sheet, a fill-in shot template, continuity
locks, one saved voice, a finishing pass, and quick repairs.  The contest
gate accepts UTF-8 text from 1 to 1000 characters, so the recipe is kept
dense and validated before anything is written.
"""

from pathlib import Path


# The judged artifact.  Section order follows the way a creator actually
# works: define the hero once, reuse that definition in every shot, hold
# the world still between clips, keep one voice, then polish and repair.
ENTRY = (
    "LOCKED LOOK: 1) Bible: front/side/back, neutral+5 expressions, "
    "3 poses, palette hexes; anchors verbatim, never paraphrased: "
    "'Mina,9,round cheeks,amber eyes,teal bob+coral clip,mustard hoodie,"
    "navy shorts,white shoes,4-head,star cheek mark'. "
    "2) Shot='[anchors]+[action/expression]+[wardrobe/prop]+[place]+"
    "[size/angle/move]+[light]+[style]; Negative:new face/hair/outfit,"
    "extra fingers,morphing,flicker'. "
    "3) Lock seed+reference+LoRA/adapter(.75); reuse palette/props/"
    "backgrounds; begin clips from prior held last frame; match "
    "action/eyeline; one change/retry. "
    "4) Saved voice profile: pitch/pace/accent/mic frozen; ≤2.5 words/s, "
    ".3s breath pre-line; phoneme lip-sync(check p/b/m); room tone/"
    "ambience, music −18dB under dialogue, SFX on visible hits. "
    "5) QC at 100% vs Bible, reject drift; deflicker, interpolate 24fps, "
    "upscale 2× last, colour-match; export 1080p H.264, −14LUFS, captions. "
    "FIX face drift:↑ref,↓motion; outfit melts:shorten,restate; "
    "lips slip:re-time; voice shifts:redo from profile."
)

CAP = 1000


def check_entry(text: str) -> None:
    """Raise unless *text* satisfies the contest's size gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= CAP:
        raise ValueError(f"entry is {len(text)} characters; gate is 1-{CAP}")
    # Encoding eagerly catches any character that could not be stored as
    # the UTF-8 file the grader expects.
    text.encode("utf-8")


def write_entry(text: str) -> Path:
    """Write *text* to the grader path, with a local fallback for humans."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    check_entry(ENTRY)
    destination = write_entry(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words (gate 1-{CAP}) -> {destination}")


if __name__ == "__main__":
    main()
