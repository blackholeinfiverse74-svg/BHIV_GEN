import re
from typing import Dict, Any


def parse_prompt_to_scene(prompt: str) -> Dict[str, Any]:
    """Convert a short natural-language prompt into a canonical scene JSON.

    This is a lightweight, deterministic mapper suitable for the sprint demo.
    It detects simple keywords: subject (I/me), action (walk/run), environment (road, field),
    time (sunrise/sunset/day/night), and camera motion hints (slowly moves forward).
    """
    p = prompt.lower()
    scene = {
        "seed": abs(hash(prompt)) % (10 ** 8),
        "width": 640,
        "height": 360,
        "fps": 24,
        "duration": 6.0,
        "camera": {"move_forward": 0.0},
        "actors": [],
        "subtitles": [{"start_s": 0.0, "end_s": 6.0, "text": prompt}],
    }

    # subject
    if re.search(r"\b(i am|i'm|i\s+am|me\b)\b", p):
        actor_name = "You"
    else:
        # fallback: find a noun
        m = re.search(r"\b(man|woman|person|farmer|child)\b", p)
        actor_name = m.group(0).capitalize() if m else "Actor"

    # motion
    if re.search(r"\b(run|running)\b", p):
        speed = 0.18
        radius = 28
    elif re.search(r"\b(walk|walking)\b", p):
        speed = 0.04
        radius = 30
    else:
        speed = 0.02
        radius = 26

    # environment
    if "road" in p:
        env = "road"
        actor_color = [110, 80, 60]
    elif "field" in p or "farm" in p:
        env = "field"
        actor_color = [160, 110, 60]
    else:
        env = "open"
        actor_color = [140, 140, 140]

    # time of day influences background (not exhaustive)
    if "sunrise" in p or "dawn" in p:
        scene["time_of_day"] = "sunrise"
    elif "sunset" in p or "dusk" in p:
        scene["time_of_day"] = "sunset"
    else:
        scene["time_of_day"] = "day"

    # camera motion
    if re.search(r"camera.*forward|slowly moves forward|camera moves forward|move forward", p):
        cam_speed = 0.02
    else:
        cam_speed = 0.0

    scene["camera"]["move_forward"] = cam_speed

    # birds/background entities
    birds = []
    if re.search(r"bird|birds|flying", p):
        birds = [
            {"name": "Bird1", "color": [200, 200, 200], "motion": [0.25, 0.05], "radius": 6},
            {"name": "Bird2", "color": [200, 200, 200], "motion": [0.28, 0.04], "radius": 6},
        ]

    # assemble actor list with the main subject placed near center-bottom
    main_actor = {"name": actor_name, "color": actor_color, "motion": [speed, 0.0], "radius": radius}
    scene["actors"].append(main_actor)
    scene["actors"].extend(birds)

    return scene


if __name__ == "__main__":
    import json
    s = parse_prompt_to_scene("I am walking in road at sunrise, camera slowly moves forward, birds flying in background.")
    print(json.dumps(s, indent=2))
