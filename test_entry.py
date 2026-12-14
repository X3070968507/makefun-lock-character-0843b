"""Checks for the locked-look entry: gate, coverage, output, and badges."""

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT))

from main import CAP, ENTRY, check_entry  # noqa: E402

SLUG = "u-jackxyz72-lock-the-character-lock-the-look-5384e976"
REPO = "X3070968507/makefun-lock-character-0843b"


def test_entry_within_cap():
    check_entry(ENTRY)
    assert 1 <= len(ENTRY) <= CAP
    assert ENTRY.strip()


def test_entry_covers_the_brief():
    required = [
        # Character sheet and identity anchors.
        "front/side/back", "expressions", "poses", "palette", "anchors",
        # Shot template and negative prompt.
        "[action/expression]", "[wardrobe/prop]", "[place]",
        "[size/angle/move]", "[light]", "[style]", "Negative:",
        # Continuity between shots.
        "seed", "reference", "LoRA/adapter", "backgrounds", "last frame",
        # Sound and lip-sync.
        "voice profile", "words/s", "lip-sync", "ambience", "music", "SFX",
        # Finishing quality and repairs.
        "deflicker", "interpolate", "upscale", "export", "FIX",
    ]
    missing = [term for term in required if term not in ENTRY]
    assert not missing, f"entry is missing brief elements: {missing}"


def test_main_writes_entry():
    subprocess.run(
        [sys.executable, "-P", "-s", "main.py"],
        check=True,
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    candidates = [pathlib.Path("/output/entry.txt"), ROOT / "output/entry.txt"]
    written = [p.read_text(encoding="utf-8") for p in candidates if p.exists()]
    assert ENTRY in written


def test_readme_badges():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"https://make.fun/badge/{SLUG}.svg" in readme
    assert f"https://make.fun/badge/{SLUG}/{REPO}/rank.svg" in readme
    assert f"https://make.fun/badge/{SLUG}/{REPO}/reward.svg" in readme
    assert f"https://make.fun/bounty/{SLUG}" in readme


if __name__ == "__main__":
    test_entry_within_cap()
    test_entry_covers_the_brief()
    test_main_writes_entry()
    test_readme_badges()
    print(f"PASS: {len(ENTRY)} chars within 1-{CAP}; brief, output, badges OK")
