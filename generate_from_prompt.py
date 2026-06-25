import sys
import json
from pathlib import Path
from rich import print

from bhiv_gen.prompt_parser import parse_prompt_to_scene
from bhiv_gen.generator import DeterministicFrameGenerator
from bhiv_gen.assembler import assemble_frames_to_mp4, write_subtitles, write_metadata
from bhiv_gen.rl_evaluator import evaluate_scene


def generate(prompt: str, out_dir: str = "outputs/from_prompt"):
    out = Path(out_dir)
    if out.exists():
        import shutil

        shutil.rmtree(out)
    frames_dir = out / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    scene = parse_prompt_to_scene(prompt)
    scene_path = out / "scene.json"
    with open(scene_path, "w", encoding="utf-8") as f:
        json.dump(scene, f, indent=2)

    print("[green]Parsed prompt into scene. Rendering frames...[/green]")
    gen = DeterministicFrameGenerator(scene, str(frames_dir))
    evidence = gen.render()
    print(f"[blue]Rendered {evidence['frames']} frames in {evidence['render_time_s']:.2f}s[/blue]")

    mp4_path = out / "from_prompt.mp4"
    subs_path = out / "from_prompt.srt"
    meta_path = out / "metadata.json"
    eval_path = out / "evaluation.json"

    print("[green]Assembling MP4...[/green]")
    assemble_frames_to_mp4(str(frames_dir), str(mp4_path), fps=scene.get('fps', 24))

    print("[green]Writing subtitles and metadata...[/green]")
    write_subtitles(scene.get('subtitles', []), str(subs_path), fps=scene.get('fps', 24))
    meta = {
        "evidence": evidence,
        "generator": "DeterministicFrameGenerator",
        "prompt": prompt,
    }
    write_metadata(meta, str(meta_path))

    print("[green]Running RL evaluator (evidence-only)...[/green]")
    eval_out = evaluate_scene(str(frames_dir), str(eval_path))
    print(f"[bold]Evaluation:[/bold] {eval_out}")

    print(f"[bold green]Done. Outputs in {out}/[/bold green]")
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
    else:
        prompt = input("Enter a short scene prompt: ")
    generate(prompt)
