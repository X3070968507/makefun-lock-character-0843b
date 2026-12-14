"""Entry for make.fun bounty: Lock the Character, Lock the Look (u-jackxyz72-lock-the-character-lock-the-look-5384e976)"""
import pathlib

ENTRY = "LOCK FORMULA — 1) Character Bible (never rewrite): reference sheet (front/side/back, neutral+6 expressions, 3 poses, palette) + identity anchors verbatim every prompt: [name, age, face/eyes/nose, hair, signature outfit+colors, proportions, mark]. 2) Shot: '[anchors], [action/expression], [wardrobe/prop state], [location], [camera: size+angle+move], [lighting/time], [style] --negative: new face, outfit change, extra fingers, morphing, flicker'. 3) Continuity: same seed + reference image/LoRA/adapter, fixed weight; locked palette/wardrobe/props; storyboard, first/last-frame bridging, match cuts on action/eyeline. 4) Voice: one profile/clone, fixed pitch/pace/accent; dialogue timed to shot, lip-sync, room tone; ambience/music/SFX ducked under lines. 5) QC: upscale, interpolate, deflicker, frame-check vs Bible, color-match, export master+captions. FIX: face drifts→raise reference weight, lower motion; outfit morphs→repeat anchors, simplify action; voice shifts→reuse profile, re-time."
CAP = 1000

def main():
    assert 1 <= len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars outside gate 1-{CAP}"
    try:
        out = pathlib.Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = pathlib.Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words (gate 1-{CAP}) -> {out}")

if __name__ == "__main__":
    main()
