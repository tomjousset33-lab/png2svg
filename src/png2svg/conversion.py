from pathlib import Path

from PIL import Image

from png2svg.color_sampling import average_color
from png2svg.geometry import hexagon_vertices
from png2svg.grid import hexagon_centers
from png2svg.svg import write_svg


def _sample_coordinates(center_x, center_y, radius, width, height):
    """Return a handful of pixel coordinates inside one hexagon, clamped to the image."""
    offsets = [
        (0, 0),
        (radius / 2, 0),
        (-radius / 2, 0),
        (0, radius / 2),
        (0, -radius / 2),
        (radius / 2, radius / 2),
        (-radius / 2, -radius / 2),
    ]

    coordinates = []
    for dx, dy in offsets:
        x = min(max(round(center_x + dx), 0), width - 1)
        y = min(max(round(center_y + dy), 0), height - 1)
        coordinates.append((x, y))

    return coordinates


def convert(input_path: Path, output_path: Path, radius: float) -> None:
    """Convert a PNG picture into a hexagonal SVG wallpaper."""
    image = Image.open(input_path).convert("RGB")
    width, height = image.size

    hexagons = []
    for center_x, center_y in hexagon_centers(width, height, radius):
        coordinates = _sample_coordinates(center_x, center_y, radius, width, height)
        color = average_color(image, coordinates)
        vertices = hexagon_vertices(center_x, center_y, radius)
        hexagons.append((vertices, color))

    write_svg(output_path, width, height, hexagons)
