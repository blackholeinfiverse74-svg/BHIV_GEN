import sys
import os
import shutil
import json
from pathlib import Path
import imageio


def ingest_tmp4(tmp4_path: str, outputs_dir: str = "outputs") -> dict:
    p = Path(tmp4_path)
    if not p.exists():
        raise FileNotFoundError(f"Provided file does not exist: {tmp4_path}")

    out = Path(outputs_dir)
    out.mkdir(parents=True, exist_ok=True)

    dest = out / p.name
    shutil.copy2(p, dest)

    # extract basic metadata using imageio
    try:
        reader = imageio.get_reader(str(dest))
        meta = reader.get_meta_data()
        reader.close()
    except Exception:
        meta = {"error": "could not read metadata"}

    evidence = {
        "source": str(p),
        "dest": str(dest),
        "metadata": meta,
    }
    with open(out / (p.stem + "_ingest_evidence.json"), "w", encoding="utf-8") as f:
        json.dump(evidence, f, indent=2)

    return evidence


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ingest_tmp4.py /path/to/tmp4.mp4")
        sys.exit(1)
    info = ingest_tmp4(sys.argv[1])
    print("Ingested:", info)
