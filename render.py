import subprocess
from pathlib import Path


def render_scene(scene_name: str, quality: str = "m", media_dir: str = "media") -> str:
    """Render a Manim scene from `scenes.py` and return the output MP4 path."""

    # Map to manim quality flags. See `manim --help`.
    quality_flag = {"l": "l", "m": "m", "h": "h"}.get(quality, "m")

    media_dir_path = Path(media_dir)
    media_dir_path.mkdir(parents=True, exist_ok=True)

    cmd = [
        "manim",
        f"-q{quality_flag}",
        "--format",
        "mp4",
        "--media_dir",
        str(media_dir_path),
        "scenes.py",
        scene_name,
    ]

    subprocess.run(cmd, check=True)

    videos_dir = media_dir_path / "videos"
    candidates = list(videos_dir.rglob(f"*{scene_name}*.mp4"))
    if not candidates:
        raise FileNotFoundError(f"No output MP4 found for scene {scene_name} in {videos_dir}")

    # Pick the newest file in case multiple renders exist.
    output = max(candidates, key=lambda p: p.stat().st_mtime)
    return str(output.resolve())
