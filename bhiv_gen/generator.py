import os
import json
import hashlib
import time
from typing import Dict, Any

from PIL import Image, ImageDraw, ImageFont
import numpy as np


class DeterministicFrameGenerator:
    """Simple deterministic renderer that produces frame sequences from a scene.

    This is a placeholder 'indigenous' generator: deterministic, seed-driven, and
    easily replaceable by a neural-backed generator that implements the same
    interface.
    """

    def __init__(self, scene: Dict[str, Any], out_dir: str):
        self.scene = scene
        self.out_dir = out_dir
        os.makedirs(self.out_dir, exist_ok=True)

    def _frame_path(self, idx: int) -> str:
        return os.path.join(self.out_dir, f"frame_{idx:05d}.png")

    def render(self) -> Dict[str, Any]:
        seed = int(self.scene.get("seed", 42))
        np.random.seed(seed)
        width = int(self.scene.get("width", 640))
        height = int(self.scene.get("height", 360))
        fps = int(self.scene.get("fps", 24))
        duration = float(self.scene.get("duration", 4.0))
        frames = int(duration * fps)

        actors = self.scene.get("actors", [])
        camera = self.scene.get("camera", {})
        # camera.move_forward is speed in normalized fraction of width per second
        cam_speed = float(camera.get("move_forward", 0.0))

        start = time.time()
        for i in range(frames):
            img = Image.new("RGB", (width, height), color=(30, 30, 40))
            draw = ImageDraw.Draw(img)

            t = i / fps
            # background subtle gradient deterministic by seed and t
            bg_val = int(30 + 40 * (0.5 + 0.5 * np.sin(2 * np.pi * (t / max(0.1, duration)))))
            overlay = Image.new("RGB", (width, height), (bg_val, bg_val + 5, bg_val + 10))
            img = Image.blend(img, overlay, 0.08)
            draw = ImageDraw.Draw(img)

            # render actors as circles deterministically
            # camera offset (apply as simple horizontal shift)
            cam_dx = int(cam_speed * width * t)

            for a in actors:
                name = a.get("name", "A")
                color = tuple(a.get("color", [200, 120, 80]))
                path = a.get("motion", [0.1, 0.0])
                # deterministic position based on name hash and time
                h = int(hashlib.md5(name.encode()).hexdigest()[:6], 16)
                base_x = (h % (width - 100)) + 50
                base_y = ((h >> 8) % (height - 100)) + 50
                dx = int(path[0] * width * np.sin(2 * np.pi * (t + (h % 7) / 7)))
                dy = int(path[1] * height * np.cos(2 * np.pi * (t + (h % 11) / 11)))
                r = a.get("radius", 30)
                # apply camera horizontal offset
                bbox = [base_x + dx - r - cam_dx, base_y + dy - r, base_x + dx + r - cam_dx, base_y + dy + r]
                draw.ellipse(bbox, fill=tuple(color))
                # actor label
                draw.text((base_x + dx - r - cam_dx, base_y + dy - r - 12), name, fill=(255, 255, 255))

            # overlay frame counter
            draw.text((8, height - 20), f"frame {i+1}/{frames}", fill=(200, 200, 200))

            path = self._frame_path(i)
            img.save(path)

        elapsed = time.time() - start

        # collect evidence
        evidence = {
            "frames": frames,
            "fps": fps,
            "seed": seed,
            "width": width,
            "height": height,
            "duration": duration,
            "render_time_s": elapsed,
        }
        meta_path = os.path.join(self.out_dir, "render_evidence.json")
        with open(meta_path, "w") as f:
            json.dump(evidence, f, indent=2)

        return evidence


if __name__ == "__main__":
    import sys
    import pathlib

    scene_path = sys.argv[1] if len(sys.argv) > 1 else "demo_scene.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "outputs/frames"
    with open(scene_path) as sf:
        scene = json.load(sf)
    g = DeterministicFrameGenerator(scene, out)
    print(g.render())
