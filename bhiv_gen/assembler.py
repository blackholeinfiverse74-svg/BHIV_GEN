import os
import json
from typing import Dict, Any
import imageio


def assemble_frames_to_mp4(frames_dir: str, out_path: str, fps: int = 24):
    files = sorted([f for f in os.listdir(frames_dir) if f.endswith('.png')])
    if not files:
        raise FileNotFoundError("No frames found in " + frames_dir)
    writer = imageio.get_writer(out_path, fps=fps)
    for f in files:
        img = imageio.imread(os.path.join(frames_dir, f))
        writer.append_data(img)
    writer.close()


def write_subtitles(subtitles: Dict[str, Any], out_path: str, fps: int):
    # subtitles: list of {start_s, end_s, text}
    lines = []
    for i, s in enumerate(subtitles):
        start = s['start_s']
        end = s['end_s']
        def fmt(t):
            h = int(t // 3600)
            m = int((t % 3600) // 60)
            sec = t % 60
            return f"{h:02d}:{m:02d}:{sec:06.3f}".replace('.', ',')
        lines.append(str(i+1))
        lines.append(f"{fmt(start)} --> {fmt(end)}")
        lines.append(s['text'])
        lines.append("")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def write_metadata(meta: Dict[str, Any], out_path: str):
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(meta, f, indent=2)
