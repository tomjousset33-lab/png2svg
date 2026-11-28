from pathlib import Path

from PIL import Image

from png2svg.conversion import convert


def test_convert_creates_svg_with_hexagons_matching_image_color(tmp_path: Path) -> None:
    """End-to-end: a uniformly red PNG should produce an SVG full of red hexagons."""
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.svg"

    image = Image.new("RGB", (20, 20), color=(255, 0, 0))
    image.save(input_path)

    convert(input_path, output_path, radius=5)

    content = output_path.read_text(encoding="utf-8")

    assert "<svg" in content
    assert "<polygon" in content
    assert "#ff0000" in content
