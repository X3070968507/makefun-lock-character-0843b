# Lock the Character, Lock the Look

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/X3070968507/makefun-lock-character-0843b/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/X3070968507/makefun-lock-character-0843b/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Bounty: https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976

A reusable recipe for a short animated story that keeps one original character recognizable in every scene, shot, expression and pose, with a single steady voice and a clean finish. It packs a frozen character Bible with verbatim identity anchors, a fill-in shot template with a negative prompt, continuity locks (seed, reference image, LoRA/adapter, palette, props, backgrounds, last-frame transitions), sound defaults (saved voice profile, dialogue timing, phoneme lip-sync, ambience, music and SFX levels), a QC/export pass (deflicker, interpolation, upscale, colour-match), and a short repair list into one dense formula another creator can run end to end.

## Entry

> LOCKED LOOK: 1) Bible: front/side/back, neutral+5 expressions, 3 poses, palette hexes; anchors verbatim, never paraphrased: 'Mina,9,round cheeks,amber eyes,teal bob+coral clip,mustard hoodie,navy shorts,white shoes,4-head,star cheek mark'. 2) Shot='[anchors]+[action/expression]+[wardrobe/prop]+[place]+[size/angle/move]+[light]+[style]; Negative:new face/hair/outfit,extra fingers,morphing,flicker'. 3) Lock seed+reference+LoRA/adapter(.75); reuse palette/props/backgrounds; begin clips from prior held last frame; match action/eyeline; one change/retry. 4) Saved voice profile: pitch/pace/accent/mic frozen; ≤2.5 words/s, .3s breath pre-line; phoneme lip-sync(check p/b/m); room tone/ambience, music −18dB under dialogue, SFX on visible hits. 5) QC at 100% vs Bible, reject drift; deflicker, interpolate 24fps, upscale 2× last, colour-match; export 1080p H.264, −14LUFS, captions. FIX face drift:↑ref,↓motion; outfit melts:shorten,restate; lips slip:re-time; voice shifts:redo from profile.

(992 characters, 101 words; gate 1–1000 characters.)

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` (falling back to `./output/entry.txt`) after validating it against the 1000-character gate.

## Test

```bash
python3 test_entry.py
```

Checks the character gate, coverage of the brief (character sheet, shot template, continuity, sound, QC, repairs), that `main.py` writes the entry, and that the make.fun badges above point at this bounty and repository.

## License

MIT — see [LICENSE](LICENSE).
