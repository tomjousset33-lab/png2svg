import argparse
from pathlib import Path

from png2svg.conversion import convert


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the png2svg command-line tool."""
    parser = argparse.ArgumentParser(
        prog="png2svg",
        description="Convert a PNG picture into a hexagonal SVG wallpaper.",
    )
    parser.add_argument("input", help="Path to the input PNG file.")
    parser.add_argument("output", help="Path to the output SVG file.")
    parser.add_argument(
        "--radius",
        type=float,
        default=10.0,
        help="Radius of each hexagon in pixels (default: 10.0).",
    )
    return parser


def main() -> None:
    """Entry point for the png2svg command."""
    parser = build_parser()
    args = parser.parse_args()
    convert(Path(args.input), Path(args.output), radius=args.radius)


if __name__ == "__main__":
    main()
