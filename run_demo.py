import os
import json
import shutil
from pathlib import Path
from rich import print

from bhiv_gen.generator import DeterministicFrameGenerator
from bhiv_gen.assembler import assemble_frames_to_mp4, write_subtitles, write_metadata
from bhiv_gen.rl_evaluator import evaluate_scene


def main():
    root = Path.cwd()
    outputs = root / "outputs"
    frames_dir = outputs / "frames"
    mp4_path = outputs / "demo.mp4"
    subs_path = outputs / "demo.srt"
    meta_path = outputs / "metadata.json"
    eval_path = outputs / "evaluation.json"

    # cleanup
    if outputs.exists():
        shutil.rmtree(outputs)
    frames_dir.mkdir(parents=True, exist_ok=True)

    # allow overriding scene by environment or arg
    scene_path = root / (os.environ.get('BHIV_SCENE', 'scene_farm_sunrise.json'))
    with open(scene_path) as f:
        scene = json.load(f)

    print("[green]Rendering frames...[/green]")
    gen = DeterministicFrameGenerator(scene, str(frames_dir))
    evidence = gen.render()
    print(f"[blue]Rendered {evidence['frames']} frames in {evidence['render_time_s']:.2f}s[/blue]")

    print("[green]Assembling MP4...[/green]")
    assemble_frames_to_mp4(str(frames_dir), str(mp4_path), fps=scene.get('fps', 24))

    print("[green]Writing subtitles and metadata...[/green]")
    write_subtitles(scene.get('subtitles', []), str(subs_path), fps=scene.get('fps', 24))
    meta = {
        "evidence": evidence,
        "generator": "DeterministicFrameGenerator",
    }
    write_metadata(meta, str(meta_path))

    print("[green]Running RL evaluator (evidence-only)...[/green]")
    eval_out = evaluate_scene(str(frames_dir), str(eval_path))
    print(f"[bold]Evaluation:[/bold] {eval_out}")

    print("[bold green]Done. Outputs in outputs/[/bold green]")


if __name__ == "__main__":
    main()
