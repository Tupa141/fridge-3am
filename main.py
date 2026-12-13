"""One Image: The Fridge at 3 A.M.

Writes the entry image (1024x1024 PNG, under 1 MiB) to /output/entry.png.
The scene: at 3:00 a.m. the milk carton stands guard with a flashlight
while the pickles play poker around a cake with a slice missing.
Standard library only.
"""

from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    assert data.startswith(b"\x89PNG\r\n\x1a\n"), "entry asset must be a PNG"
    assert len(data) <= 1_048_576, "entry image must be at most 1 MiB"
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)


if __name__ == "__main__":
    main()
