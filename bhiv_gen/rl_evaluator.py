import os
import json
import numpy as np
import imageio
from typing import Dict, Any


def compute_frame_mse(a, b):
    return float(((a.astype('float32') - b.astype('float32')) ** 2).mean())


def evaluate_temporal_consistency(frames_dir: str) -> Dict[str, Any]:
    files = sorted([f for f in os.listdir(frames_dir) if f.endswith('.png')])
    if len(files) < 2:
        return {"score": 1.0, "reason": "single_frame_or_empty"}
    mses = []
    prev = imageio.imread(os.path.join(frames_dir, files[0]))
    for f in files[1:]:
        cur = imageio.imread(os.path.join(frames_dir, f))
        mses.append(compute_frame_mse(prev, cur))
        prev = cur
    mean_mse = float(np.mean(mses))
    # normalize score: lower MSE -> higher score in [0,1]
    score = float(max(0.0, 1.0 - (mean_mse / (255.0 ** 2))))
    return {"mean_mse": mean_mse, "score": score, "frames": len(files)}


def evaluate_scene(frames_dir: str, out_path: str) -> Dict[str, Any]:
    out = {
        "temporal_consistency": evaluate_temporal_consistency(frames_dir),
    }
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=2)
    return out
