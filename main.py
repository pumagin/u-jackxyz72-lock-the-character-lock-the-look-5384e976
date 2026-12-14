from pathlib import Path

TEXT = """LOCK THE LOOK
1 SHEET 16:9: front/side/back/3-4, 6 faces, 4 poses, props. Lock palette/proportions; anchor verbatim: "Miso, 3-heads-tall, round face, copper bob/white left streak, amber eyes, cheek freckle triangle, teal hoodie #0E7C86, mustard scarf, red sneakers, flat cel."
2 SHOT: [anchor]+[action/emotion]+[35mm/framing/move]+[place/light]+[style]. Neg: hair/outfit change, extra fingers, morphing face, photoreal.
3 CONTINUITY: seed-4217 family, hero ref .8, LoRA/adapter if any, first/last frames, wardrobe/prop/set bible; cut on action, match eyeline/direction. Reject if thumbnail lacks streak/scarf.
4 SOUND: locked voice ID (warm alto); dialogue first, 140wpm, .3s beats; viseme lip-sync, closed m/b/p. Ambience/music -30/-18dB under speech; SFX on contact only.
5 FINISH: 720p; deflicker/inpaint, 2x upscale, pans interpolated 24fps; export 1920x1080 H.264 16Mbps; check start/mid/end frames.
FIX drift: ref up/motion down; swap: restate/shorten; lips: re-time; flicker: deflicker first."""

def main() -> None:
    out = Path("/output") if Path("/output").exists() else Path("out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT))

if __name__ == "__main__":
    main()
